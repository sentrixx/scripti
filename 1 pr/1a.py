
def create_layer(name, geometry, crs, features):
    return {
        "name": name,
        "geometry": geometry,
        "crs": crs,
        "features": features
    }


def add_layer(layers, layer):
    layers.append(layer)


def find_layer_by_name(layers, name):
    for layer in layers:
        if layer["name"] == name:
            return layer
    return None


def filter_by_geometry(layers, geometry):
    result = []
    for layer in layers:
        if layer["geometry"] == geometry:
            result.append(layer)
    return result


def count_total_features(layers):
    total = 0
    for layer in layers:
        total += layer["features"]
    return total


def print_layer(layer):
    print("Слой:", layer["name"])
    print("  Геометрия:", layer["geometry"])
    print("  CRS:", layer["crs"])
    print("  Объектов:", layer["features"])


def print_all_layers(layers):
    for layer in layers:
        print_layer(layer)
        print()


if __name__ == "__main__":
    # Создаём и добавляем пять тестовых слоёв.
    layers = []
    add_layer(layers, create_layer("regions_2024", "Polygon", "EPSG:4326", 120))
    add_layer(layers, create_layer("cities", "Point", "EPSG:4326", 340))
    add_layer(layers, create_layer("roads", "LineString", "EPSG:3857", 650))
    add_layer(layers, create_layer("lakes", "Polygon", "EPSG:32645", 84))
    add_layer(layers, create_layer("rivers", "LineString", "EPSG:32645", 40))

    print("Все слои:")
    print_all_layers(layers)

    print("Поиск слоя 'cities':")
    found = find_layer_by_name(layers, "cities")
    if found is None:
        print("Слой не найден")
    else:
        print_layer(found)
    print()

    print("Слои с геометрией Polygon:")
    polygons = filter_by_geometry(layers, "Polygon")
    if not polygons:
        print("Слоёв с такой геометрией нет")
    else:
        print_all_layers(polygons)

    print("Всего объектов во всех слоях:", count_total_features(layers))
