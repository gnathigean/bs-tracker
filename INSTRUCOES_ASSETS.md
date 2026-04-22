# Guia de Preparação de Assets

Para que o BS-Counter funcione, você precisa fornecer imagens (templates) dos ícones que o jogo mostra na tela. O programa usa essas imagens para "comparar" com o que está vendo na gameplay.

## 1. Pastas
Certifique-se de que as imagens estão dentro da pasta `assets/`.

## 2. Imagens Necessárias
Salve as imagens com os seguintes nomes (exatos):

- `kill_icon.png`: O ícone de caveira ou confirmação de kill que aparece no **centro** da tela.
- `headshot_icon.png`: O ícone de headshot que aparece no **centro** da tela.
- `death_icon.png`: O ícone que aparece quando você morre (se desejar trackear mortes).

## 3. Como tirar o Print perfeito
1. Jogue uma partida e grave um pequeno trecho ou tire um screenshot no momento exato da kill/headshot.
2. Abra o print em um editor de imagem (Paint, Photoshop, etc).
3. Recorte **apenas o ícone**, bem rente às bordas. 
4. **IMPORTANTE:** Não inclua fundo transparente. O fundo deve ser o original do jogo no momento da captura.
5. Salve em formato `.png`.

## 4. Dica de Performance
Tente tirar o print em uma resolução próxima da que você joga habitualmente. O algoritmo de detecção (Template Matching) é sensível a mudanças bruscas de tamanho.

---
**Após colocar as imagens na pasta assets/, você pode rodar o `main.py`!**
