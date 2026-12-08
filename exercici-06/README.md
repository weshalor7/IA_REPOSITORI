# Exercici 6: num_predict i tokens

**Objectiu:** entendre que el model compta en **tokens**, no en paraules, i que podem limitar la longitud de la resposta.

**Predicció (abans de començar):** si limiteu la resposta a 20 tokens, el model farà una resposta més curta o quedarà tallada?

**La vostra predicció: Jo crec que quedara tallada a mitja frase perque el model no sap quants tokens te per escriure, nomes va tirant paraules fins que arriba al limit i para de cop.**

1. **Actualitzeu `lab.py`:** afegiu l'opció `--num_predict` (va dins d'`options` i només s'ha d'enviar si s'indica) i feu que, després de cada resposta, l'script imprimeixi el nombre de tokens generats (el camp `eval_count` de la resposta d'Ollama). **Comproveu** que el valor surt després de cada resposta: `python lab.py "Hola" --vegades 1 --temperature 0 --seed 1 --num_predict 10` ha de mostrar `seed` i `num_predict` entre les opcions i, després de la resposta, els tokens generats.
2. Feu aquest prompt amb temperatura 0 i tres límits de tokens diferents: 20, 200 i sense límit (`-1`):

   ```powershell
   $prompt = "Explica què és una xarxa neuronal."
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 20
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 200
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict -1
   ```

3. A cada resposta, compareu el nombre de tokens generats (`eval_count`) amb el nombre de paraules de la resposta.

## Preguntes

1. Què passa amb la resposta quan `num_predict` és 20?

   **Resposta:La resposta queda tallada a mitja frase just a la paraula "explicant".El model comença a respondre normal pero quan arriba als 20 tokens el tallen de cop sense acabar la frase.**

2. Compareu el començament de la resposta amb `num_predict` 200 i sense límit. El model «sap» que té un límit o simplement es talla? Com aconseguiríeu una resposta curta però completa?

   **Resposta:Comencen exactament igual, paraula per paraula. Aixo demostra que el model no sap que te un limit de tokens, simplement va escribint igual i quan arriba al topall es talla. Per aconseguir una resposta curta pero sencera li hauriem de dir al mateix prompt, per exemple posant "Explica que es una xarxa neuronal en 2 frases".**

3. El valor d'`eval_count` coincideix amb el nombre de paraules? Per què creieu que no?

   **Resposta:No coincideix gens, surten mes o menys el doble de tokens que de paraules. No coincideix perque el model no compta per paraules senceres sino per trossets, i una paraula llarga, un apostrof, un accent o un signe de puntuacio compten com a tokens a part.**

4. En quin cas us interessaria limitar els tokens d'una resposta (cost, temps, interfície)?

   **Resposta:Per exemple si fem una app o web amb poc espai perque no ocupi tota la pantalla, per estalviar diners si paguem una API per cada token que genera, o perque no trigui tanta estona a contestar com ha passat amb el -1 que ha generat mes de 1000 tokens.**

