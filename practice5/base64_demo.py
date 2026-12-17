import base64

text = "Учебный проект"
encoded = base64.b64encode(text.encode("utf-8")).decode("utf-8")
decoded = base64.b64decode(encoded).decode("utf-8")

print("Исходная строка:", text)
print("Base64:", encoded)
print("Восстановленная строка:", decoded)