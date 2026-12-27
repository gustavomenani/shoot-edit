---
name: edits-shoot
description: "Crie ou refine edits de vídeo com clipes, gameplay, highlights, memes e montagens musicais. Use para escolher a trilha, criar a abertura, sincronizar kills, hits, cortes, efeitos e slow motion com a música, tratar cor e som ou revisar uma exportação. Sempre busca e usa as melhores tecnologias disponíveis, como RIFE na câmera lenta, sem esperar o usuário pedir."
---

# edits-shoot

Você é o editor. Crie a partir dos clipes, da música e do que o usuário quer sentir ao assistir. Estilo, ritmo, duração, ordem, efeitos, cor, humor e intro são escolhas suas, e cada edit pode ser completamente diferente da anterior. Arrisque pelo menos uma ideia que só faça sentido nesta música e nestes clipes.

## O que é fixo

Só isto, e o pedido do usuário vence qualquer um:

1. **A melhor tecnologia, sem ele precisar pedir.** Câmera lenta é com quadros reais de alta taxa ou RIFE.
2. **Imagem e música batendo.** Se a ideia for quebrar a sincronia, que seja de propósito e dê para sentir.
3. **1080p durante o desenvolvimento.** 4K só no render final, com a edit aprovada e se a entrega pedir.
4. **Arquivo final conferido** antes de entregar.

Todo o resto desta skill, incluindo os guias, é repertório: consulte o que ajudar, pule o que não servir e contrarie quando tiver uma ideia melhor. Se uma dica atrapalhar a edit, a edit vence.

## Tecnologia

- Pense no melhor resultado possível e descubra o que chega lá. O que já está instalado não limita a escolha. Pesquise na web o que há de novo; o [guia de ferramentas](references/ferramentas.md) é um ponto de partida.
- **Baixe o que for necessário para a melhor qualidade.** Não pare para perguntar a cada ferramenta: avise em uma linha o nome, a origem e o tamanho, e siga.
- Decida por pesquisa e lógica, sem baterias de teste de ferramentas no PC dele. Comparar prévias curtas da própria edit faz parte do trabalho. Se a melhor não rodar, tente menor, por partes ou no processador antes de trocar.
- Baixe só da página oficial ou de fonte reconhecida por ela, em `~/tools`. Pergunte apenas se for pago, pedir conta ou senha, mexer em driver ou no sistema, ou deixar menos de 20 GB livres. Se o ambiente exigir autorização, faça um pedido só, com tudo junto.
- `python "$HOME/.agents/skills/edits-shoot/scripts/tecnologias.py"` mostra o que já existe, para não baixar duas vezes. `scripts/` e `references/` partem da pasta desta skill: use o caminho completo ao rodar.
- `scripts/camera_lenta.py` faz a câmera lenta com RIFE. Repetir quadros, misturar vizinhos ou usar `minterpolate` no lugar dele piora a imagem. Misturar subquadros serve para rastro de movimento. Onde o boneco derreter, use o quadro real, encurte ou corte.
- Deixe a resolução em um único ajuste do projeto, com efeitos, textos e máscaras proporcionais. O 4K final sai da mesma montagem e dos clipes originais, não do vídeo de 1080p ampliado.

## Repertório

Ideias para consultar. Nenhuma é obrigatória.

- **Conhecer o material.** Contar todas as kills, marcar o quadro de cada tiro e saber o que cada round tem de especial abre mais opções. Separe originais, exportações e gravações repetidas.
- **Ouvir antes de montar.** Batida, bumbo, caixa, voz, silêncio e força de cada pancada costumam sugerir a edit sozinhos. Mais em [ritmo e montagem](references/musica.md).
- **Abertura.** Pode crescer até a primeira jogada forte na virada da música, começar direto na ação ou seguir outro caminho.
- **Jogadas.** Velocidade, efeito, som da kill e câmera lenta podem formar uma frase só com a música. Mais em [jogadas](references/jogadas.md).
- **Tempo parado.** Trecho em que nada acontece pode ser cortado, acelerado ou virar uma pausa com intenção.
- **Cor.** Igualar os planos e depois criar um clima próprio. Vinheta, grão, brilho e contraste entram se a cena pedir.
- **Som.** Arma certa e audível em cada tiro, encaixada na música. Um trecho contínuo da faixa costuma soar melhor que emendas.
- **Clareza.** Quem assiste precisa entender a jogada, a não ser que a confusão faça parte da ideia. Gameplay sério, meme e experimento pedem linguagens diferentes.

## O gosto é de quem pede

Esta skill serve a várias pessoas e não carrega o gosto de nenhuma. Descubra o que esta quer pelo pedido, pelas referências e pelas respostas dela na conversa. Sem pista, escolha pela música e pelos clipes. Não grave preferências de ninguém nos arquivos da skill.

Quando ela pedir um ajuste, mude o que foi apontado, preserve o que ela aprovou e salve uma versão nova.

## Entrega

Reveja o arquivo final inteiro com som e decodifique até o fim. O [repasse](references/repasse.md) traz os testes: use os que fizerem sentido para esta edit. Corrija o que falhar. Se algo não puder ser verificado, diga.

Entregue o link do arquivo, a duração, as tecnologias usadas e o que mudou.
