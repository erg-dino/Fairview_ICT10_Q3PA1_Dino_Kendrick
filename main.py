from pyscript import document


def calculate_total(event):
    try:
        price = float(document.getElementById("price").value)
        quantity = int(document.getElementById("quantity").value)

        if price <= 0:
            document.getElementById("total").textContent = "Item price must be greater than 0."
        elif quantity <= 0:
            document.getElementById("total").textContent = "Quantity must be at least 1."
        else:
            # Apply the discount based on the subtotal.
            total = price * quantity
            if total >= 200:
                total *= 0.90
            elif total >= 100:
                total *= 0.95

            document.getElementById("total").textContent = (
                "Final Total: ₱{:.2f}".format(round(total, 2))
            )
    except ValueError:
        document.getElementById("total").textContent = "Please enter numbers only."
