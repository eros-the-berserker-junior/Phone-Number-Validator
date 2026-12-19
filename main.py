import importlib

try:
    phonenumbers = importlib.import_module("phonenumbers")
    geocoder = importlib.import_module("phonenumbers.geocoder")
    carrier = importlib.import_module("phonenumbers.carrier")
    timezone = importlib.import_module("phonenumbers.timezone")
except ModuleNotFoundError:
    print("Erro: a biblioteca 'phonenumbers' nao esta instalada. Execute: pip install phonenumbers")
    raise SystemExit(1)
raw_number = input("Coloque o numero de telemovel com codigo postal: ").strip()
numero = phonenumbers.parse(raw_number, "pt")
valido = phonenumbers.is_valid_number(numero)
possivel = phonenumbers.is_possible_number(numero)
formatado = phonenumbers.format_number(
    numero, phonenumbers.PhoneNumberFormat.INTERNATIONAL
)

print(f"Valido: {valido}")
print(f"Possivel: {possivel}")
print(f"Formatado: {formatado}")
print(f"Regiao: {geocoder.description_for_number(numero, 'pt')}")
print(f"Rede: {carrier.name_for_number(numero, 'pt')}")
print(f"Timezones: {timezone.time_zones_for_number(numero)}")
print(f"Codigo Postal: +{numero.country_code}")
print(f"Numero Nacional: {numero.national_number}")
