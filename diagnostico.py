import subprocess 
import shutil
from datetime import datetime
BYTES_POR_GB = 1024 * 1024 * 1024

def rodar(comando):
        resultado = subprocess.run(comando.split(), capture_output=True, text=True)
        return resultado.stdout

def funcionou(comando):
    resultado = subprocess.run(comando.split(), capture_output=True, text=True)
    return resultado.returncode == 0

def verificar_sistema():
    linhas = []
    chip = rodar("sysctl -n machdep.cpu.brand_string").strip()
    linhas.append(f"Chip: {chip}")

    macos = rodar("sw_vers --productVersion").strip()
    linhas.append(f"macOS: {macos}")
    return linhas

def verificar_hardware():
    linhas = []
    ram = rodar("sysctl -n hw.memsize").strip()
    ram = int(ram)
    ram = ram / BYTES_POR_GB
    linhas.append(f"Memória RAM: {ram:.2f} GB")
    return linhas

def verificar_bateria():
    linhas = []
    bateria = rodar("system_profiler SPPowerDataType")
    quebra = bateria.split("\n")
    traducoes = {
        "Cycle Count": "Ciclos da bateria",
        "Condition": "Condição da bateria",
        "Maximum Capacity": "Capacidade máxima da bateria",
        "State of Charge (%)": "Carga atual (%)",
    }
    capacidade = None
    for linha in quebra:
        for chave, rotulo in traducoes.items():
            if chave in linha:
                valor = linha.split(":", 1)[1].strip()
                linhas.append(f"{rotulo}: {valor}")
                if chave == "Maximum Capacity":
                    capacidade = int(valor.replace("%", ""))
    if capacidade is None:
        linhas.append("Capacidade da bateria: não disponível")
    else:
        if capacidade >= 80:
            status_bateria = "✅"
        elif capacidade >= 70:
            status_bateria = "⚠️"
        else:
            status_bateria = "❌"
        linhas.append(f"Saúde da bateria: {capacidade}% {status_bateria}")
    return linhas

def verificar_disco():
    linhas = []
    disco = shutil.disk_usage("/")
    total_gb = disco.total / BYTES_POR_GB
    usado_gb = disco.used / BYTES_POR_GB
    livre_gb = disco.free / BYTES_POR_GB
    linhas.append(f"Espaço total do disco: {total_gb:.2f} GB")
    linhas.append(f"Espaço usado do disco: {usado_gb:.2f} GB")
    linhas.append(f"Espaço livre do disco: {livre_gb:.2f} GB")

    porcentagem = usado_gb / total_gb * 100
    if porcentagem < 80:
        status = "✅"
    elif porcentagem < 90:
        status = "⚠️"
    else:
        status = "❌"
    linhas.append(f"Uso do disco: {porcentagem:.0f}% {status}")
    return linhas

def verificar_seguranca():
    linhas = []
    seguranca = [
        ("Firewall", "/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate", "State = 1"),
        ("Gatekeeper", "spctl --status", "assessments enabled"),
        ("FileVault", "fdesetup status", "FileVault is On"),
    ]
    for nome, comando, palavra in seguranca:
        resultado = rodar(comando)
        if palavra in resultado:
            linhas.append(f"{nome}: ✅ ligado")
        else:
            linhas.append(f"{nome}: ❌ desligado")
    return linhas

def verificar_conexao():
    linhas = []
    if funcionou("ping -c 3 8.8.8.8"):
        linhas.append("Conexão com a internet: ✅")
    else:
        linhas.append("Conexão com a internet: ❌")
    return linhas 

relatorio = {
    "💻 Sistema": verificar_sistema(),
    "🔋 Bateria": verificar_bateria(),
    "🖥️ Hardware": verificar_hardware(),
    "💾 Disco": verificar_disco(),
    "🔒 Segurança": verificar_seguranca(),
    "🌐 Conexão": verificar_conexao(),
}

data_arquivo = datetime.now().strftime("%Y-%m-%d_%H%M")   
data_legivel = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open(f"relatorio_{data_arquivo}.md", "w") as arquivo:
    arquivo.write("# Relatório de Diagnóstico do Sistema\n\n")
    arquivo.write(f"Data e hora: {data_legivel}\n\n")
    for secao, linhas in relatorio.items():
        arquivo.write(f"\n## {secao}\n\n")
        for linha in linhas:
            arquivo.write(f"- {linha}\n")
print(f"\n📄 Relatório salvo em relatorio_{data_arquivo}.md")