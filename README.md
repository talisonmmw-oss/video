# Realista 3D — teste em nuvem (gratuito)

Este repositório prepara um serviço de teste no Render usando exclusivamente o plano **Free**.

## O que faz
- Instala Python, FFmpeg, ModernGL, glcontext e Mesa EGL/llvmpipe no container.
- Exibe uma página para enviar o ZIP original da skill.
- Tenta renderizar um frame de teste da primeira cena em 320×568.
- Devolve o PNG se o contexto EGL e o motor funcionarem.

## Implantação
1. Abra o Blueprint do Render ligado a este repositório.
2. Confira que o serviço está no plano **Free** (US$ 0).
3. Não selecione upgrade, disco persistente, worker, cron ou outro recurso pago.
4. Aplique somente se o custo mostrado for US$ 0.

## Limitações do plano gratuito
O serviço pode hibernar após 15 minutos sem tráfego, tem 512 MB de RAM, pode reiniciar e perde arquivos temporários. O plano gratuito não inclui workers, tarefas one-off ou disco persistente. Por isso, este repositório testa apenas um frame curto; renderizações longas podem exceder a CPU/RAM disponíveis.

## Segurança
O endpoint só aceita ZIP de até 25 MB e verifica caminhos de extração. Não envie projetos ou arquivos privados.
