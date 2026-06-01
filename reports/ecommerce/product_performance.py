from typing import List, Dict


class ProductPerformance:

    def analyze(
        self,
        products: List[Dict]
    ) -> Dict:

        total_products = len(products)

        total_sales = 0

        best_product = None
        best_sales = 0

        worst_product = None
        worst_sales = float("inf")

        for product in products:

            sales = int(
                product.get(
                    "sales",
                    0
                )
            )

            total_sales += sales

            if sales > best_sales:
                best_sales = sales
                best_product = product.get(
                    "name"
                )

            if sales < worst_sales:
                worst_sales = sales
                worst_product = product.get(
                    "name"
                )

        average_sales = (
            total_sales / total_products
            if total_products else 0
        )

        return {
            "total_products": total_products,
            "total_sales": total_sales,
            "average_sales": round(
                average_sales,
                2
            ),
            "best_selling_product": best_product,
            "best_sales": best_sales,
            "lowest_selling_product": worst_product,
            "lowest_sales": (
                0
                if worst_sales == float("inf")
                else worst_sales
            )
        }