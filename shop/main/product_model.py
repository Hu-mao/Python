
from Product import Product


class ProductModel:

    products = [
        Product(
            1,
            "Apple iPhone 16",
            "https://placehold.co/600x400?text=iPhone+16",
            39999,
            4.9
        ),
        Product(
            2,
            "Samsung Galaxy S25",
            "https://placehold.co/600x400?text=Samsung+S25",
            34999,
            4.8
        ),
        Product(
            3,
            "Apple MacBook Air",
            "https://placehold.co/600x400?text=MacBook+Air",
            49999,
            5.0
        ),
        Product(
            4,
            "Sony PlayStation 5",
            "https://placehold.co/600x400?text=PlayStation+5",
            22999,
            4.7
        )
    ]

    @staticmethod
    def get_all_products():
        return ProductModel.products

    @staticmethod
    def get_product_by_id(product_id):
        for product in ProductModel.products:
            if product.id == product_id:
                return product

        return None

    @staticmethod
    def create_product(product):
        if ProductModel.products:
            product.id = max(
                p.id for p in ProductModel.products
            ) + 1
        else:
            product.id = 1

        ProductModel.products.append(product)

        return product
