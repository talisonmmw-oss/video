# Realista 3D — teste em nuvem

Este repositório prepara **um único serviço web no plano Free do Render** para testar o motor Realista 3D em OpenGL/EGL por software.

## Como testar
1. Abra o endereço público do serviço.
2. Envie o arquivo ZIP original `realista-3d-codigo-plugin.zip`.
3. Clique em **Testar renderização**.
4. Se o EGL/Mesa funcionar, o servidor devolve um PNG do primeiro frame da cena orbital.

## Custo e recursos
A configuração do serviço seleciona explicitamente o plano **Free**. Não há banco de dados, disco persistente, worker, cron ou outro serviço adicional neste projeto. Não selecione upgrades nem recursos pagos no painel. Se o Render não oferecer o plano Free para esta conta/região, pare sem confirmar qualquer opção paga.

O plano gratuito tem limites de CPU, memória e disponibilidade. O serviço pode hibernar, reiniciar ou não ter recursos suficientes para renderizar. Este teste gera somente uma imagem pequena; não é a renderização do vídeo completo.

## Segurança
O endpoint aceita ZIP de até 25 MB e verifica caminhos de extração. Envie apenas o ZIP original da skill, sem arquivos privados.
