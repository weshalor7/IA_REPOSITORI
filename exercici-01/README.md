# Exercici 1: la temperatura

**Objectiu:** veure que amb temperatura 0 el model és previsible (però no per això encerta), que a mesura que puja les respostes es fan més variades i que la temperatura no canvia res quan la pregunta només té una resposta correcta.

**Predicció (abans de començar):** què creieu que passarà amb les respostes quan pugeu la temperatura?

**La vostra predicció:**

## Primera prova: una paraula

1. Inicieu el model i fixeu la temperatura a 0:

   ```
   ollama run gemma3:4b
   >>> /set parameter temperature 0
   ```

2. Escriviu aquest prompt, llegiu la resposta, anoteu-la a la **taula 1** i feu `/clear`. Repetiu-ho fins a tenir **3 respostes** (una a cada columna):

   ```
   Digues una paraula en català de més de 10 lletres. Respon només amb la paraula.
   ```

3. Repetiu el pas 2 amb `/set parameter temperature 0.8` i, després, amb `/set parameter temperature 1.5`. Cada temperatura és una fila de la taula.

**Taula 1: la paraula**

| Temperatura | Resposta 1 | Resposta 2 | Resposta 3 |
| :- | :- | :- | :- |
| 0 | Estratègia|Estratègia |Estratègia |
| 0.8 |Estratègia |Distorsió |Excepcionalitat |
| 1.5 | Estratègia|Estratègia| Responsabilitat|

## Segona prova: una pregunta amb una sola resposta

4. Feu el mateix que a la primera prova (3 respostes per temperatura, amb `/clear` entre cadascuna), però només amb les temperatures 0 i 1.5 i amb aquest altre prompt. Comenceu per la temperatura 0: torneu-la a fixar amb `/set parameter temperature 0`, perquè ara la teniu a 1.5. Anoteu les respostes a la **taula 2**, encara que sembli que sempre sortirà el mateix: és justament el que voleu comprovar:

   ```
   Quina és la capital de França? Respon només amb el nom.
   ```

**Taula 2: la capital de França**

| Temperatura | Resposta 1 | Resposta 2 | Resposta 3 |
| :- | :- | :- | :- |
| 0 | París| París| París|
| 1.5 |París |París |París |

## Preguntes

1. Mireu la taula 1. Les tres respostes amb temperatura 0 són iguals? Per què? Compteu les lletres de la paraula: en té més de 10? Que sempre surti la mateixa paraula vol dir que sigui correcta?

    **Resposta:Sí, amb temperatura 0 les tres respostes són, perquè el model tria sempre el token més probable. La paraula té 10 lletres, així que no en té més de 10 i no compleix el que demanava. Que surti sempre igual no vol dir que sigui correcta: el model és consistent, però en aquest cas s'equivoca.**

2. Què passa quan pugeu la temperatura? Surten paraules diferents? N'hi ha alguna que no tingui més de 10 lletres o que no sembli una paraula real?

   **Resposta: Surten més paraules diferents. Amb 0 sempre sortia «Estratègia», amb 0.8 van sortir tres paraules diferents i amb 1.5 en van sortir dues («Estratègia» dues vegades i «Responsabilitat»). Totes semblen paraules reals, però no totes tenen més de 10 lletres: «Estratègia» en té 10 i «Distorsió» en té 9. «Excepcionalitat» i «Responsabilitat» sí que compleixen, perquè en tenen 15.**

3. Mireu la taula 2. Les respostes sobre la capital canvien tant com les de la paraula quan puja la temperatura? Per què creieu que la temperatura hi té tan poc efecte? (Pista: quantes respostes correctes té cada pregunta? La temperatura només dona varietat quan el model dubta entre diverses opcions.)

   **Resposta:No, les sis respostes són «París», tant amb 0 com amb 1.5. La pregunta només té una resposta correcta i el model no dubta, així que pujar la temperatura gairebé no canvia res. En canvi, hi ha moltes paraules que podrien respondre la primera pregunta.**

4. Amb les vostres paraules: què fa el paràmetre `temperature`?

   **Resposta:Controla quant s'arrisca el model quan tria el següent token. Amb 0 tria sempre el més probable, i amb valors alts pot triar-ne d'altres menys probables, per això hi ha més varietat. No fa que el model encerti més.**

