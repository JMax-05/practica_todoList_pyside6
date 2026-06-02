### 1. Crear el entorno virtual

```bash
python -m venv .venv
```

### 2. Activar el entorno virtual

En terminal normal (cualquiera de windows)
```bash
.venv/Scripts/activate
```

En terminal Git
```bash
source .venv/Scripts/activate
```

---

### 3. Ejecutar (Instalar) el `requirements.txt`

```bash
pip install -r requirements.txt

```

---

### 4. Actualizar el `requirements.txt`

```bash
pip freeze > requirements.txt

```

---

### 5. Desactivar el entorno virtual

```bash
deactivate

```