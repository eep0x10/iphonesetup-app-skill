#!/usr/bin/env bash
# macOS + Xcode completo. Execute da raiz do projeto iOS.
set -euo pipefail

if [[ $# -ne 3 ]]; then
  printf 'Uso: bash build-unsigned.sh projeto.xcodeproj esquema pasta-de-saida\n' >&2
  exit 2
fi
project_path="$1"
scheme="$2"
output="$3"
if [[ "$(uname -s)" != Darwin ]]; then
  printf 'Este build requer macOS com Xcode completo.\n' >&2
  exit 2
fi
if [[ ! -d "$project_path" || -z "$scheme" ]]; then
  printf 'Projeto/workspace inexistente ou esquema vazio.\n' >&2
  exit 2
fi
case "$project_path" in
  *.xcodeproj) project_args=(-project "$project_path") ;;
  *.xcworkspace) project_args=(-workspace "$project_path") ;;
  *) printf 'Informe um .xcodeproj ou .xcworkspace.\n' >&2; exit 2 ;;
esac
mkdir -p "$output"
output="$(cd "$output" && pwd -P)"
ipa="$output/App.ipa"
if [[ -e "$ipa" || -e "$ipa.sha256" ]]; then
  printf 'A pasta já contém App.ipa ou seu checksum; escolha uma nova saída.\n' >&2
  exit 2
fi
work="$(mktemp -d "$output/.ios-build.XXXXXX")"
# Remove somente o diretório temporário criado por esta execução.
trap 'rm -rf -- "$work"' EXIT
xcodebuild -version
xcodebuild "${project_args[@]}" -scheme "$scheme" \
  -configuration Release -sdk iphoneos -destination 'generic/platform=iOS' \
  -derivedDataPath "$work/DerivedData" \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY='' build
shopt -s nullglob
apps=("$work/DerivedData/Build/Products/Release-iphoneos/"*.app)
if [[ ${#apps[@]} -ne 1 ]]; then
  printf 'Esperado um app principal; adapte o empacotamento aos produtos do projeto.\n' >&2
  exit 1
fi
mkdir -p "$work/package/Payload"
/usr/bin/ditto "${apps[0]}" "$work/package/Payload/$(basename "${apps[0]}")"
(cd "$work/package" && /usr/bin/zip -qry "$ipa" Payload)
(cd "$output" && shasum -a 256 App.ipa > App.ipa.sha256)
printf 'Gerados: %s e %s\n' "$ipa" "$ipa.sha256"
