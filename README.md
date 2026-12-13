# paired-coverage-attribution

## Français

Attribuer une variation de couverture aux entrées communes et nouvelles.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m paired_coverage_attribution examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Attribuer une variation de couverture aux entrées communes et nouvelles

### Limites

Analyse de données fournies localement. Les résultats dépendent des hypothèses indiquées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Attribute coverage changes to common and new samples.

Synthetic data; no network access or secret required.

```sh
python -m paired_coverage_attribution examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Attribute coverage changes to common and new samples

### Limits

Analysis of supplied local data. Results depend on the stated assumptions.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Atribuir cambios de cobertura a muestras comunes y nuevas.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m paired_coverage_attribution examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Atribuir cambios de cobertura a muestras comunes y nuevas

### Límites

Análisis de datos locales proporcionados. Los resultados dependen de las hipótesis indicadas.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://scikit-learn.org/stable/modules/model_evaluation.html
