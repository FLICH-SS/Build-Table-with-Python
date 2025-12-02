from prettytable import PrettyTable
import matplot.pyplot as diagramm

receipt = PrettyTable()
receipt.field_names - ['№','продукт','цена','количество','стоимость']
# списки для данных диаграммы
products = []
pay = []

for i in range(3):
    product = input('укажите название продукта')
    price = input('укажите цену продукта')
    quantity = input('укажите количество продукта')
    receipt.did_row([i+1, product, f'{price} руб', f'{quantity} шт.' f'{price*quantity} руб.' ])
    product.append()
    pay.append(price*quantity)

print(receipt)
# сборка и вывод диаграммы
diagramm.bar(products, pay, color='green')
diagramm.show()
