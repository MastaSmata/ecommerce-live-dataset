from sqlalchemy import (
    Integer,
    Float,
    String,
    Date,
    DateTime,
    Numeric,
)

SQL_DTYPES = {
    "dim_campaigns": {
        "campaign_id": String(50),
        "campaign_type": String(100),
        "channel": String(100),
        "start_date": Date(),
        "end_date": Date(),
        "total_revenue": Numeric(12, 2),
        "campaign_name": String(255),
        "budget": Numeric(12, 2),
    },

    "dim_channels": {
        "channel_name": String(255),
        "channel_category": String(100),
        "traffic_type": String(100),
    },

    "dim_customers": {
        "customer_id": String(50),
        "gender": String(100),
        "age": Integer(),
        "country": String(100),
        "region": String(100),
        "city": String(100),
        "acquisition_date": Date(),
    },

    "fact_inventory": {
        "product_id": String(50),
        "warehouse_id": String(50),
        "date_id": Date(),
        "stock_in": Integer(),
        "stock_out": Integer(),
        "current_stock": Integer(),
        "reorder_level": Integer(),
        "inventory_value": Numeric(12, 2),
    },

    "fact_marketing": {
        "campaign_id": String(50),
        "channel_name": String(255),
        "date": Date(),
        "ad_spend": Numeric(12, 2),
        "impressions": Integer(),
        "clicks": Integer(),
        "conversions": Integer(),
    },

    "dim_products": {
        "product_id": String(50),
        "product_name": String(255),
        "price": Numeric(12, 2),
        "sub_category": String(100),
        "category": String(100),
        "brand": String(100),
        "supplier_id": String(50),
        "unit_cost": Numeric(12, 2),
    },

    "fact_returns": {
        "return_id": String(50),
        "order_id": String(50),
        "product_id": String(50),
        "return_reason": String(255),
        "refund_amount": Numeric(12, 2),
        "return_date": Date(),
    },

    "fact_sales": {
        "order_id": String(50),
        "customer_id": String(50),
        "product_id": String(50),
        "ship_mode": String(100),
        "quantity": Integer(),
        "discount": Numeric(12, 2),
        "unit_cost": Numeric(12, 2),
        "price": Numeric(12, 2),
        "refund_status": String(100),
        "revenue": Numeric(12, 2),
        "order_date": Date(),
        "channel": String(100),
        "campaign_type": String(100),
        "campaign_id": String(50),
    },
}
