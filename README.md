# Astra · November Rain 3D

Visualização musical interativa de *November Rain*, do Guns N’ Roses. O projeto inclui os modelos de guitarra solo, guitarra base e baixo elétrico, além de piano, bateria e orquestra.

![Guitarra solo e tablatura](November-Rain.jpg)

## Abrir

Baixe e abra `Astra-November-Rain-3D.html` no Chrome ou em outro navegador com WebGL. O HTML inclui o MP3 e funciona offline. Selecione **Original** para ouvir a gravação completa ou **Recriação** para ouvir o arranjo instrumental gerado no navegador. Use **Solo I**, **Solo II** e **Final** para saltar até os solos de guitarra.

A recriação inclui notas, bends, casas e dedilhados estimados. Os vocais estão presentes no MP3 original. A visualização do palco representa o arranjo do Astra.

## Arquivos

- `Astra-November-Rain-3D.html` contém a experiência completa.
- `assets/November-Rain.mp3` contém o áudio usado na experiência.
- `november/` contém a análise, o arranjo MIDI, os modelos adicionais e os scripts de compilação e verificação.
- `astra/index.html` é o modelo HTML usado na compilação.
- As três imagens JPEG mostram a guitarra, o dedilhado e o palco.

## Gerar o HTML

Execute a partir da raiz do repositório com Python 3.

```sh
python november/build.py
```

Para refazer a análise musical, instale o FFmpeg e as dependências de Python:

```sh
python -m pip install -r requirements.txt
mkdir -p .analysis
ffmpeg -y -i assets/November-Rain.mp3 -ar 12000 -ac 2 -f f32le .analysis/nov.raw
python november/analyze.py
python november/score.py
python november/build.py
```

Para verificar os controles em Chromium:

```sh
python -m playwright install chromium
python november/check.py
```
