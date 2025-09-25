from pyscript import document

product_names = {
    "pansitbato_cb": "Pansit Bato",
    "bicolexpress_cb": "Bicol Express",
    "tinuktok_cb": "Tinuktok",
    "kalingking_cb": "Kalingking",
    "pinakru_cb": "Pinakru"
}

def calculate_total(event=None):
    prices = {
        "pansitbato_cb": 159,
        "bicolexpress_cb": 149,
        "tinuktok_cb": 139,
        "kalingking_cb": 99,
        "pinakru_cb": 99
    }
    total = 0
    checked = 0
    for prod_id, price in prices.items():
        if document.getElementById(prod_id).checked:
            total += price
            checked += 1

    if checked == 0:
        document.getElementById("output").innerText = "Please select at least one product before confirming."
        return

    document.getElementById("output").innerText = f"Total: ₱{total:.2f}"

def confirm_order(event=None):
    prices = {
        "pansitbato_cb": 159,
        "bicolexpress_cb": 149,
        "tinuktok_cb": 139,
        "kalingking_cb": 99,
        "pinakru_cb": 99
    }
    selected = []
    total = 0
    for prod_id, price in prices.items():
        if document.getElementById(prod_id).checked:
            selected.append(product_names[prod_id])  # <-- Use mapping here
            total += price

    customer_name = document.getElementById("name").value.strip()
    lastname = document.getElementById("lastname").value.strip()
    email = document.getElementById("email").value.strip()
    contact = document.getElementById("contact").value.strip()

    if not customer_name or not lastname or not email or not contact:
        document.getElementById("output2").innerText = "Please fill in all customer details before confirming."
        return

    if not selected:
        document.getElementById("output2").innerText = "Please select at least one product before confirming."
        return

    message = (
        f"Order confirmed for {customer_name} {lastname}!\n"
        f"Products: {', '.join(selected)}\n"
        f"Total: ₱{total:.2f}\n"
        f"Thank you for your order."
    )
    document.getElementById("output2").innerText = message

def clear_content(event=None):
    document.getElementById("output").innerText = ""
    document.getElementById("output2").innerText = ""
    document.getElementById("name").value = ""
    document.getElementById("lastname").value = ""
    document.getElementById("email").value = ""
    document.getElementById("contact").value = ""
    for prod_id in ["pansitbato_cb", "bicolexpress_cb", "tinuktok_cb", "kalingking_cb", "pinakru_cb"]:
        document.getElementById(prod_id).checked = False