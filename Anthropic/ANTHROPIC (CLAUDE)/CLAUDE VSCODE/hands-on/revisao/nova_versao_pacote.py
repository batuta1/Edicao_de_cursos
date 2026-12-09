"""Da ao pacote Rise uma versao de pacote nova (como faz uma nova exportacao do Rise).

Troca a versao antiga (8 caracteres no fim do identificador do manifest) em exatamente 3 lugares:
imsmanifest.xml (identifier), scormcontent/index.html (cpv do suspend_data) e
scormdriver/preloadIntegrity.js (COURSE_PACKAGE_VERSION). Tudo o mais sai identico byte a byte.
Uso: python nova_versao_pacote.py ENTRADA.zip SAIDA.zip
"""
import re, secrets, string, sys, zipfile, pathlib

ALVOS = {
    'imsmanifest.xml': r'(<manifest identifier="[A-Za-z0-9_-]{32})([A-Za-z0-9_-]{8})(")',
    'scormcontent/index.html': r'(cpv: ")([A-Za-z0-9_-]{8})(")',
    'scormdriver/preloadIntegrity.js': r'(COURSE_PACKAGE_VERSION = ")([A-Za-z0-9_-]{8})(")',
}


def main():
    ent, sai = sys.argv[1], sys.argv[2]
    if pathlib.Path(sai).exists():
        sys.exit(f'{sai} ja existe. Nada foi gravado.')
    nova = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(8))
    with zipfile.ZipFile(ent) as zin:
        antigas, novos = set(), {}
        for nome, padrao in ALVOS.items():
            t = zin.read(nome).decode('utf-8')
            achados = re.findall(padrao, t)
            if len(achados) != 1:
                sys.exit(f'{nome}: esperava 1 ocorrencia, achei {len(achados)}')
            antigas.add(achados[0][1])
            novos[nome] = re.sub(padrao, lambda m: m.group(1) + nova + m.group(3), t, count=1).encode('utf-8')
        if len(antigas) != 1:
            sys.exit(f'versoes diferentes entre os arquivos: {antigas}')
        antiga = antigas.pop()
        with zipfile.ZipFile(sai, 'w', zipfile.ZIP_DEFLATED) as zout:
            for i in zin.infolist():
                dados = novos.get(i.filename, zin.read(i.filename))
                zout.writestr(zipfile.ZipInfo(i.filename, i.date_time), dados, compress_type=zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(sai) as zs:
            assert sorted(zs.namelist()) == sorted(zin.namelist())
            mudou = sorted(n for n in zin.namelist() if zs.read(n) != zin.read(n))
            assert mudou == sorted(ALVOS), mudou
            for n in ALVOS:
                t = zs.read(n).decode('utf-8')
                assert antiga not in t and nova in t, n
    print(f'OK: versao do pacote {antiga} -> {nova}; mudaram so {", ".join(sorted(ALVOS))}')


if __name__ == '__main__':
    main()
