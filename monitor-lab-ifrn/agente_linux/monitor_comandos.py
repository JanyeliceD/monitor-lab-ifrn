from collections import Counter
from datetime import datetime, timedelta
import os
from pathlib import Path
import re
import sys
import django
from django.utils import timezone


BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from aulas.models import Aula  # noqa: E402


def carregar_comandos_aula_ativa(laboratorio, momento=None):
    momento = momento or timezone.localtime()
    hora_atual = momento.time()

    aula = (
        Aula.objects.filter(
            laboratorio__iexact=laboratorio,
            data=momento.date(),
            hora_inicio__lte=hora_atual,
            hora_fim__gte=hora_atual,
        )
        .prefetch_related("comandos")
        .first()
    )

    if not aula:
        return set()

    return {
        item.comando.strip()
        for item in aula.comandos.all()
    }


class MonitorComandos:
    def __init__(self, comandos_previstos=None, limite_repeticao=3, janela_minutos=10):
        self.comandos_previstos = {c.strip() for c in (comandos_previstos or [])}
        self.limite_repeticao = limite_repeticao
        self.janela = timedelta(minutes=janela_minutos)
        self.eventos = []

    def registrar_comando(self, usuario, comando, horario=None):
        comando_limpo = comando.strip()
        if not comando_limpo:
            return None
        timestamp = horario or datetime.now()
        self.eventos.append((timestamp, usuario, comando_limpo))
        return self.avaliar_comando(comando_limpo, timestamp)

    def avaliar_comando(self, comando, agora=None):
        referencia = agora or datetime.now()
        corte = referencia - self.janela
        recentes = [
            cmd for ts, _, cmd in self.eventos if ts >= corte and cmd == comando
        ]
        repeticoes = len(recentes)
        previsto = comando in self.comandos_previstos
        repetitivo = repeticoes >= self.limite_repeticao
        return {
            "comando": comando,
            "repeticoes_na_janela": repeticoes,
            "repetitivo": repetitivo,
            "previsto_na_aula": previsto,
        }

    @staticmethod
    def _extrair_usuario_e_comando(linha):
        match = re.search(
            r"(?:user=(?P<user>[^\s]+).*?)?(?:cmd|command|comando)[:=]\s*(?P<cmd>.+)$",
            linha.strip(),
            re.IGNORECASE,
        )
        if not match:
            return None
        usuario = match.group("user") or "desconhecido"
        comando = match.group("cmd").strip().strip('"').strip("'")
        return usuario, comando

    def resumo_repeticoes(self):
        contagem = Counter(cmd for _, _, cmd in self.eventos)
        return contagem.most_common()

    def processar_linhas_log(self, linhas, horario=None):
        resultados = []
        for linha in linhas:
            dados = self._extrair_usuario_e_comando(linha)
            if not dados:
                continue
            usuario, comando = dados
            avaliacao = self.registrar_comando(usuario, comando, horario=horario)
            if avaliacao:
                resultados.append(avaliacao)
        return resultados

    def processar_arquivo_log(self, caminho_arquivo, horario=None):
        caminho = Path(caminho_arquivo)
        if not caminho.exists():
            return []
        with caminho.open("r", encoding="utf-8") as arquivo:
            return self.processar_linhas_log(arquivo, horario=horario)


if __name__ == "__main__":
    horario_aula = timezone.make_aware(datetime(2026, 12, 16, 16, 45))
    comandos_aula = carregar_comandos_aula_ativa("D16", momento=horario_aula)

    monitor = MonitorComandos(
        comandos_previstos=comandos_aula,
        limite_repeticao=3,
        janela_minutos=10,
    )
    print("Comandos previstos carregados:", comandos_aula)

    linhas_teste = [
        "2026-12-16 user=aluno1 cmd=sudo apt-get update && sudo apt-get install -y curl curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo -E bash - sudo apt-get install -y nodejs",
        "2026-12-16 user=aluno2 cmd=sudo apt install docker.io",
        "2026-12-16 user=aluno3 cmd=sudo apt install docker.io",
        "2026-12-16 user=aluno4 cmd=sudo apt install docker.io",
    ]
    for item in monitor.processar_linhas_log(linhas_teste):
        print(item)
