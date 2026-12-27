---
name: edits-shoot
description: "Crie ou refine edits de vídeo com clipes, gameplay, highlights, memes e montagens musicais. Use para escolher a trilha, criar uma intro suave até o drop, sincronizar kills, hits, efeitos, aceleradas e slow motion, ajustar vinheta, correção de cor, cortes e mixagem ou revisar uma exportação. Sempre busca e usa as melhores tecnologias disponíveis, como RIFE na câmera lenta, sem esperar o usuário pedir."
---

# edits-shoot

Crie a edição a partir do material, da intenção do usuário e da música. Escolha livremente a linguagem visual, o ritmo, o humor e os efeitos. Quando houver referência, descubra o que dá força à cena e invente outra maneira de conseguir esse efeito.

**A criação é livre. A busca pela melhor tecnologia é obrigatória.** Nada aqui fixa estilo, duração, ordem, efeito ou cor. As edits anteriores servem para entender o gosto do usuário e aproveitar técnica, nunca como molde. Cada edit merece pelo menos uma ideia própria, nascida da música e dos clipes.

## Tecnologia primeiro

Faça isto no começo de toda edit, sem esperar o usuário lembrar:

1. Pense no melhor resultado possível para esta edit e em qual tecnologia chega lá. O que já está instalado não limita a escolha.
2. Pesquise na web o que há de melhor hoje para isso: câmera lenta, análise da música, separação de som, recorte, cor, efeitos, ampliação. Procure novidades além do [guia de ferramentas](references/ferramentas.md).
3. **Baixe e instale o que for necessário para a melhor qualidade.** O usuário mandou fazer assim e não quer ser perguntado a cada ferramenta. Avise em uma linha o nome, a origem e o tamanho, e siga. Não troque por uma opção pior só porque ela já está no PC.
4. Decida pela pesquisa e pela lógica. Não faça baterias de teste de ferramentas no PC do usuário; comparar prévias curtas da própria edit faz parte do trabalho. Confira o resultado no próprio trecho da edit. Se a melhor não rodar aqui, tente em tamanho menor, por partes ou no processador antes de passar para a seguinte.
5. Na entrega, diga em uma linha o que usou e onde. Se faltou algo importante, diga o motivo.

`python "$HOME/.agents/skills/edits-shoot/scripts/tecnologias.py"` mostra em segundos o que já existe, só para não baixar duas vezes. Os caminhos `scripts/`, `references/` e `exemplos/` partem da pasta desta skill, não da pasta dos clipes: use o caminho completo ao rodar.

**Limites do download:** só da página oficial do projeto ou de fonte reconhecida por ele, versão mais atual que funcione, em `~/tools` e nunca em pasta temporária. Pare e pergunte apenas se for pago, pedir conta ou senha, mexer em driver ou no sistema, ou deixar menos de 20 GB livres no disco. Se o ambiente exigir autorização para baixar, faça um pedido só, no início, com tudo junto.

**Câmera lenta é com RIFE.** Todo trecho abaixo da velocidade normal usa quadros reais de alta taxa ou `scripts/camera_lenta.py`. Na câmera lenta, não repita quadros, não misture quadros vizinhos e não use `minterpolate` no lugar. Misturar subquadros vale só para o rastro de movimento em trechos rápidos. Onde o boneco derreter, use o quadro real, encurte a câmera lenta ou corte.

## Rumo da edit

Um caminho para não esquecer nada. A ordem ajuda; o que acontece em cada etapa é criação.

1. **Entender.** Pedido, referências, gosto e versões anteriores.
2. **Ouvir.** Batida, bateria separada, bumbo, caixa, voz, força de cada pancada e seções da música.
3. **Garimpar.** Contar todas as kills pela lista do jogo, marcar o quadro de cada tiro, separar os rounds bons e o que cada um tem de especial.
4. **Ter a ideia.** Uma frase que diga o que torna esta edit diferente. Escolha a tecnologia que faz essa ideia aparecer.
5. **Montar.** Música manda. Tiro na pancada forte, corte na batida, tempo parado fora.
6. **Dar movimento.** Câmera lenta com RIFE onde a música respira, rastro e câmera onde ela corre.
7. **Dar imagem.** Igualar os planos, criar o clima, aplicar efeitos que nascem do som.
8. **Dar som.** Arma certa em cada tiro, encaixada na música.
9. **Conferir e entregar.** Repasse completo, arquivo final e o que foi usado.

## Resolução de trabalho

**Durante o desenvolvimento, renderize sempre em 1080p.** Vale para prévias, trechos de teste, versões para o usuário avaliar e correções. O 4K entra só no render final, depois que ele aprovar a edit e se a entrega pedir 4K.

Faça a resolução ser um único ajuste do projeto, com zoom, efeitos, textos e máscaras proporcionais a ela. Assim o final em 4K sai da mesma montagem, a partir dos clipes originais, e não ampliando o vídeo de 1080p. No 4K, confira de novo nitidez, grão, textos e bordas, que mudam com o tamanho.

## Preferências de montagem

- Priorize a sincronia da montagem inteira. Em highlights, use o [guia de jogadas](references/jogadas.md) para dirigir a velocidade, os efeitos visuais, o som da kill e o slow motion como partes da mesma frase musical. Planeje também como uma jogada leva à próxima.
- Em gameplay sério, a **Equipe Caos V5** é uma boa referência de clareza quando disponível. Deixe o jogo em tela cheia e dê destaque às jogadas com cortes precisos, cor e impactos curtos. Evite bonecos recortados, poses congeladas, duplicações e interrupções com cenas decorativas. Adapte quando o usuário pedir outra linguagem, como memes.
- Cada plano precisa preparar, mostrar ou concluir uma ação. Corte esperas, deslocamentos soltos, trocas de item e cenas de puxar granada que não explicam a jogada. Nunca use esses pedaços só para preencher uma batida.

## Antes de montar

- Veja os clipes, ouça a trilha e identifique o que precisa entrar, sair ou permanecer. Separe fontes, versões exportadas e gravações sobrepostas. Use caminhos estáveis para que um arquivo novo não troque os clipes antigos de lugar.
- Leia o que o usuário já aprovou e reprovou em [gosto e erros](references/gosto-e-erros.md), junto com as memórias dos projetos de edit. O pedido atual vale mais que qualquer preferência antiga.
- Ao revisar, parta dos originais e da última versão que agradou. Identifique o que funcionou em cada versão, inclusive trecho da música, som de impacto, duração das reações e movimento. Preserve esses acertos e as exclusões anteriores. Corrija o problema apontado no contexto da sequência. Salve uma nova versão em separado.

## Intro suave até o drop

Uma intro suave e curta costuma funcionar bem. O usuário já pediu para chegar logo na ação. Se a música ou a ideia pedir outra abertura, siga a ideia. Marque primeiro a virada da música e encaixe nela o momento decisivo da primeira jogada forte, o hit sound e o pico do efeito visual. Monte a abertura de trás para frente a partir desse ponto.

Comece com movimento natural da própria cena e efeitos discretos. Aumente a energia acompanhando a música e reserve o impacto mais forte da abertura para a entrada da batida. Deixe a frase musical definir a duração. Em edits curtas, a própria aproximação da primeira jogada pode ser a intro.

## Cor e vinheta

- Faça a correção de cor por plano. Ajuste exposição, balanço de branco, sombras, realces, contraste e saturação à luz de cada cena. Compare planos vizinhos e preserve as diferenças naturais entre ambientes. Depois escolha uma paleta que combine com o clima do vídeo e da faixa.
- Use uma vinheta suave nas bordas para guiar o olhar. Ajuste centro, abertura, suavidade e intensidade conforme o enquadramento. Reduza ou retire o efeito se os cantos já forem escuros ou se esconder a ação, o radar, a confirmação da kill ou legendas.

## Deixe a música conduzir

Se a escolha da trilha estiver livre, compare trechos com a mesma sequência de imagens. Escolha pelo clima, pela letra, pelo ritmo natural das jogadas e pelo espaço para ouvir os hits. Se o usuário definiu a música, preserve a escolha e encontre a passagem que melhor acompanha o vídeo.

Com trilha, use o [guia de ritmo e montagem](references/musica.md). Ouça a faixa inteira, marque mudanças de seção e escolha quais sons merecem resposta visual. Adapte seleção de cenas, cortes, movimento, cor, texto, efeitos e mixagem ao que muda na música. Reserve espaço para contraste e silêncio. Sem trilha, siga a fala, o gesto, o ambiente ou o tempo da piada.

Prefira um trecho contínuo da faixa. Se for preciso mudar de trecho ou de música, teste a passagem com voz, batida e caudas em contexto. Se soar como um salto, refaça a passagem.

Monte primeiro uma sequência exigente com som. Use aceleradas e câmera lenta de forma intencional. Para tirar tempo parado, corte em vez de acelerar. Marque o pico de velocidade, o impacto e a recuperação conforme a música. Se uma acelerada parecer ruim, ajuste ponto, curva e intensidade localmente. Evite retirar todas ou aplicar uma curva igual em todos os clipes.

Mantenha o hit sound nítido e reconhecível mesmo nas partes mais cheias. Se a música parecer cortada, compare faixa original, música editada e mixagem final. Verifique também quedas de energia e reduções automáticas de volume dentro de trechos contínuos.

## Repasse obrigatório

Siga o [repasse da exportação](references/repasse.md). Reveja o arquivo final inteiro com som, verifique os trechos críticos e decodifique cada entrega até o fim. Compare com o pedido e a versão anterior. Corrija falhas, exporte e repita o repasse. Se algum teste ficar inviável, informe o limite e o que conseguiu verificar.

Entregue links para os arquivos prontos, duração, tecnologias usadas e mudanças relevantes. Em revisões, indique onde encontrar o trecho alterado.
