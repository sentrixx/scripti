
class AttributeTable:
    def __init__(self, layer_name, field_names):
        self.layer_name = layer_name
        self.field_names = field_names
        self.records = []

    def add_record(self, record):
        # Проверяем все ключи до добавления записи.
        for key in record:
            if key not in self.field_names:
                print("Лишнее поле:", key, "- запись не добавлена.")
                return
        self.records.append(record)

    def find_by_field(self, field, value):
        result = []
        for record in self.records:
            if field in record and record[field] == value:
                result.append(record)
        return result

    def filter_by_condition(self, field, min_value):
        result = []
        for record in self.records:
            if field in record and record[field] >= min_value:
                result.append(record)
        return result

    def count_records(self):
        return len(self.records)

    def unique_values(self, field):
        values = []
        for record in self.records:
            if field in record and record[field] not in values:
                values.append(record[field])
        return values

    def sum_field(self, field):
        total = 0
        for record in self.records:
            if field in record:
                value = record[field]
                if not isinstance(value, (int, float)):
                    print("Нельзя посчитать сумму. Поле", field, "нечисловое.")
                    return 0
                total += value
        return total

    # Выводим поля в одном порядке для всей таблицы и результатов поиска.
    def print_rows(self, records):
        for record in records:
            for field in self.field_names:
                value = record.get(field, "")
                print(str(value).ljust(14), end=" ")
            print()

    def print_all(self):
        print("Слой:", self.layer_name)
        print("Поля:", ", ".join(self.field_names))
        print("-" * 60)
        if not self.records:
            print("Таблица пуста")
        else:
            self.print_rows(self.records)


if __name__ == "__main__":
    table = AttributeTable("regions", ["id", "name", "area", "type"])

    # Тестовые записи. Площадь указана в км².
    table.add_record({"id": 1, "name": "Москва", "area": 2561, "type": "город"})
    table.add_record({"id": 2, "name": "Питер", "area": 1439, "type": "город"})
    table.add_record({"id": 3, "name": "Ленобласть", "area": 83908, "type": "область"})
    table.add_record({"id": 4, "name": "Казань", "area": 614, "type": "город"})
    table.add_record({"id": 5, "name": "Мособласть", "area": 44329, "type": "область"})

    table.print_all()

    print("\nЗаписи с типом 'город':")
    cities = table.find_by_field("type", "город")
    table.print_rows(cities)

    print("\nЗаписи с площадью от 5000 км²:")
    large_regions = table.filter_by_condition("area", 5000)
    table.print_rows(large_regions)

    print("\nУникальные типы:", table.unique_values("type"))
    print("Суммарная площадь:", table.sum_field("area"), "км²")

    print("\nПроверка добавления записи с лишним полем:")
    print("Записей до добавления:", table.count_records())
    table.add_record({"id": 6, "name": "Тула", "area": 146, "type": "город", "code": 71})
    print("Записей после попытки добавления:", table.count_records())
