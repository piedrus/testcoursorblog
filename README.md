# Mój Blog - Flask Blog z Automatycznym Deploymentem

Prosty i elegancki blog napisany w Flask z automatycznym deploymentem na atthost przez GitHub Actions.

## 🚀 Funkcjonalności

- ✅ Tworzenie, edycja i usuwanie postów
- ✅ Lista wszystkich postów na stronie głównej
- ✅ Szczegóły pojedynczego posta
- ✅ Tagi dla postów
- ✅ Responsywny design
- ✅ Automatyczny deployment na atthost przez GitHub Actions

## 📋 Wymagania

- Python 3.8+
- Konto na GitHub
- Konto na atthost z dostępem FTP/FTPS
- Git zainstalowany lokalnie

## 🛠️ Instalacja lokalna

1. **Sklonuj repozytorium (lub użyj tego katalogu)**
   ```bash
   cd blog
   ```

2. **Utwórz środowisko wirtualne**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Na Windows: venv\Scripts\activate
   ```

3. **Zainstaluj zależności**
   ```bash
   pip install -r requirements.txt
   ```

4. **Uruchom aplikację**
   ```bash
   python app.py
   ```

5. **Otwórz przeglądarkę**
   ```
   http://localhost:5000
   ```

## 📤 Deployment na atthost - Krok po Kroku

### Krok 1: Przygotowanie repozytorium GitHub

1. **Utwórz nowe repozytorium na GitHub**
   - Zaloguj się na GitHub.com
   - Kliknij "New repository"
   - Nadaj nazwę (np. `my-blog`)
   - Wybierz publiczne lub prywatne
   - **NIE** zaznaczaj "Initialize with README" (już masz pliki)
   - Kliknij "Create repository"

2. **Inicjalizuj git lokalnie i wypchnij kod**
   ```bash
   cd blog
   git init
   git add .
   git commit -m "Initial commit - Flask blog"
   git branch -M main
   git remote add origin https://github.com/TWOJA_NAZWA_UZYTKOWNIKA/my-blog.git
   git push -u origin main
   ```
   
   Zamień `TWOJA_NAZWA_UZYTKOWNIKA` i `my-blog` na swoje dane.

### Krok 2: Konfiguracja GitHub Secrets

Musisz dodać dane dostępowe FTP z atthost do GitHub Secrets, aby workflow mógł się połączyć z hostingiem.

1. **Zaloguj się do panelu atthost i znajdź dane FTP:**
   - Host FTP (np. `ftp.twoja-domena.pl` lub `ftp.atthost.pl`)
   - Nazwa użytkownika FTP
   - Hasło FTP
   - Ścieżka do katalogu (zwykle `/` lub `/public_html` lub `/domains/twoja-domena.pl/public_html`)

2. **Dodaj Secrets w GitHub:**
   - Otwórz swoje repozytorium na GitHub
   - Przejdź do **Settings** → **Secrets and variables** → **Actions**
   - Kliknij **New repository secret**
   - Dodaj następujące secrets:

     | Nazwa Secret | Wartość | Przykład |
     |--------------|---------|----------|
     | `FTP_SERVER` | Adres serwera FTP | `ftp.atthost.pl` lub `ftp.twoja-domena.pl` |
     | `FTP_USERNAME` | Nazwa użytkownika FTP | `twoja_nazwa` |
     | `FTP_PASSWORD` | Hasło FTP | `twoje_haslo` |
     | `FTP_DIR` | Ścieżka do katalogu | `/public_html` lub `/domains/twoja-domena.pl/public_html` |

   ⚠️ **UWAGA:** Jeśli używasz FTPS (port 21), upewnij się, że serwer wspiera to. Czasami atthost wymaga użycia portu 21 dla FTP lub 990 dla FTPS.

### Krok 3: Konfiguracja na atthost

1. **Sprawdź wersję Pythona:**
   - W panelu atthost sprawdź, jaką wersję Pythona masz dostępną
   - Zazwyczaj atthost wspiera Python 3.8+

2. **Skonfiguruj aplikację Flask:**
   - Upewnij się, że masz włączone wykonywanie skryptów Python w panelu
   - Sprawdź, gdzie powinien być plik startowy (zwykle `app.py` lub `wsgi.py`)

3. **Utwórz plik `.htaccess` dla mod_wsgi (jeśli atthost to wymaga):**
   - Niektóre hosty wymagają specjalnej konfiguracji
   - Skontaktuj się z supportem atthost, aby potwierdzić wymagania

### Krok 4: Pierwszy deployment

Po skonfigurowaniu secrets, workflow uruchomi się automatycznie przy każdym `push` do gałęzi `main` lub `master`.

Możesz też ręcznie uruchomić workflow:
1. Przejdź do zakładki **Actions** w GitHub
2. Wybierz workflow "Deploy to Atthost"
3. Kliknij "Run workflow"

### Krok 5: Weryfikacja

1. Sprawdź logi w GitHub Actions (zakładka **Actions**)
2. Odwiedź swoją stronę na atthost
3. Jeśli coś nie działa, sprawdź logi w panelu atthost

## 📝 Edycja workflow (jeśli potrzebujesz)

Jeśli atthost wymaga innych ustawień FTP (np. pasywny tryb, port), możesz edytować plik `.github/workflows/deploy.yml`.

## 🔧 Rozwiązywanie problemów

### Problem: Deployment się nie udaje
- **Sprawdź Secrets** - upewnij się, że wszystkie są poprawne
- **Sprawdź ścieżkę FTP_DIR** - może być inna niż `/public_html`
- **Sprawdź logi GitHub Actions** - szczegóły błędu będą tam widoczne

### Problem: Aplikacja nie działa po deployment
- **Sprawdź wersję Pythona** - upewnij się, że atthost ma odpowiednią wersję
- **Sprawdź uprawnienia plików** - upewnij się, że `app.py` ma uprawnienia do wykonania
- **Sprawdź logi w panelu atthost** - mogą tam być informacje o błędach

### Problem: Posts.json nie istnieje
- Workflow tworzy pusty plik `posts.json` automatycznie
- Jeśli chcesz zachować istniejące posty, dodaj je ręcznie po pierwszym deployment

## 📚 Struktura projektu

```
blog/
├── app.py                 # Główna aplikacja Flask
├── requirements.txt       # Zależności Pythona
├── posts.json            # Baza danych postów (JSON)
├── templates/            # Szablony HTML
│   ├── base.html
│   ├── index.html
│   ├── post_detail.html
│   ├── create_post.html
│   ├── edit_post.html
│   ├── about.html
│   └── 404.html
├── static/               # Pliki statyczne
│   └── css/
│       └── style.css
├── .github/
│   └── workflows/
│       └── deploy.yml    # GitHub Actions workflow
└── README.md
```

## 🔐 Bezpieczeństwo

⚠️ **WAŻNE:** 
- W produkcji zmień `SECRET_KEY` w `app.py` lub użyj zmiennej środowiskowej
- Rozważ dodanie autentykacji do tworzenia/edycji postów
- Rozważ użycie bazy danych (SQLite/PostgreSQL) zamiast JSON dla większej ilości postów

## 📞 Wsparcie

Jeśli masz problemy:
1. Sprawdź logi GitHub Actions
2. Sprawdź dokumentację atthost dotyczącą Python/Flask
3. Skontaktuj się z supportem atthost

## 📄 Licencja

Ten projekt jest do użytku osobistego.

