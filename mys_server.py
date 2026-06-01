from fastapi import FastAPI

catalog = {
    "tomatos": {
        "units": "boxes",
        "qty" : 1000
    },

    "wine" : {
        "units" : "bottles",
        "qty" : 500
 }
}

#FastAPI is a class
app = FastAPI( title = "New jersey API server")

@app.get("/warehouse/{product}")
async def load_truck(product,order_qty,color):

    catalog[product]["qty"] -= int(order_qty)
    return {
        "product" : product,
        "order_qty" : order_qty,
        "units" : catalog[product]["units"],
        "remaining_qty" : catalog[product]["qty"]
    }



