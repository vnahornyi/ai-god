def total(lines, discounts={}):
    amount = 0
    for line in lines:
        amount += line["price"] * line["count"]
        discounts[line["code"]] = discounts.get(line["code"], 0)
    return amount - sum(discounts.values())
