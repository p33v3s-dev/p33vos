#!/bin/sh
# Build da ISO do MVP "liga e entra" do P33VOS, passo a passo:
#
# 1. Baixa a ISO oficial do FreeBSD fixada em versoes.md (se ainda não tiver).
#    Sem fonte oficial, o build para — nunca usa imagem de terceiro.
# 2. Confere o SHA256 oficial. Se não bater, para: base adulterada não entra.
# 3. Extrai a ISO oficial para build/arvore (cópia de trabalho).
# 4. Registra o hash do kernel e do bootloader oficiais ANTES da camada.
# 5. Embute só a nossa camada (configuração M1 + perfil M6 + identificação),
#    nos lugares oficiais de configuração. Kernel/bootloader não são tocados.
# 6. Confere de novo o hash do kernel/bootloader: tem que ser idêntico.
#    Se mudou, o build falha alto — é a prova de que este MVP não divergiu da base.
# 7. Gera a ISO bootável UEFI preservando o boot oficial (El Torito) e o
#    SHA256 dela. A ISO fica em build/ (fora do repositório; release só
#    depois do teste e do "pode" do criador).
set -eu
RAIZ=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
BUILD="$RAIZ/build"
ISO_BASE="FreeBSD-15.2-RELEASE-amd64-disc1.iso"
URL="https://download.freebsd.org/ftp/releases/amd64/amd64/ISO-IMAGES/15.2/$ISO_BASE.xz"
SHA_XZ="4b1356a777473000754780522abb20a20918a6d0a768ad4f614188fc29c7da29"
SHA_ISO="ca434b4ab155ac8d68938ef19bcbbda18041dd7b67e3c9ce2ffa5ac2d5185b7a"
mkdir -p "$BUILD"
cd "$BUILD"

# 1+2) base oficial com hash conferido
[ -f "$ISO_BASE.xz" ] || curl -L --fail -o "$ISO_BASE.xz" "$URL"
echo "$SHA_XZ  $ISO_BASE.xz" | sha256sum -c -
[ -f "$ISO_BASE" ] || xz -dk "$ISO_BASE.xz"
echo "$SHA_ISO  $ISO_BASE" | sha256sum -c -

# 3) extrair a árvore oficial
rm -rf arvore && mkdir arvore
xorriso -osirrox on -indev "$ISO_BASE" -extract / arvore >/dev/null 2>&1
chmod -R u+w arvore

# 4) hash oficial de kernel e bootloader (inventário do fork suave, D24)
hash_base() {
  # kernel e loader oficiais dentro da imagem
  find arvore/boot -maxdepth 2 -type f \( -name kernel -o -name loader.efi -o -name boot1.efi \) \
    -exec sha256sum {} + | sort
}
hash_base > hashes-base-antes.txt
cat hashes-base-antes.txt

# 5) nossa camada, só configuração
mkdir -p arvore/etc/rc.conf.d arvore/boot/loader.conf.d arvore/usr/local/etc/p33vos
cp "$RAIZ/src/m1-configuracao/camada/etc/rc.conf.d/p33vos" arvore/etc/rc.conf.d/p33vos
cp "$RAIZ/src/m1-configuracao/camada/boot/loader.conf.d/p33vos.conf" arvore/boot/loader.conf.d/p33vos.conf
cat > arvore/usr/local/etc/p33vos/identidade.txt <<'EOF'
P33VOS — codinome forte (MVP liga e entra)
Base: FreeBSD 15.2-RELEASE oficial, nunca fork divergente (D24).
Camada: M1 configuração + M6 perfil KDE (demonstração).
EOF
cp "$RAIZ/assets/conceito/conceito-p33vos-v3.png" arvore/usr/local/etc/p33vos/conceito-p33vos-v3.png

# 6) neste MVP, kernel/bootloader continuam idênticos aos oficiais?
hash_base > hashes-base-depois.txt
diff hashes-base-antes.txt hashes-base-depois.txt
echo "BASE SEM FORK: kernel/bootloader idênticos aos oficiais neste MVP"

# 7) ISO bootável preservando o boot oficial (BIOS cdboot + imagem EFI
#    extraída byte a byte da ISO oficial; bootloader amigável é entrega futura D25)
dd if="$ISO_BASE" of=arvore/boot/efiboot.img bs=2048 skip=20 count=1024 status=none
rm -f p33vos-mvp-liga-e-entra.iso
xorriso -as mkisofs -R -J -V 15_2_RELEASE_AMD64_CD -b boot/cdboot -no-emul-boot \
  -eltorito-alt-boot -e boot/efiboot.img -no-emul-boot -isohybrid-gpt-basdat \
  -o p33vos-mvp-liga-e-entra.iso arvore >/dev/null 2>&1
sha256sum p33vos-mvp-liga-e-entra.iso | tee p33vos-mvp-liga-e-entra.iso.sha256
ls -lh p33vos-mvp-liga-e-entra.iso
