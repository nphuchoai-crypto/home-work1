# api/ (Tiền sảnh Presentation Layer): Nơi tiếp khách và gọi order, trả món

# endpoints.py (Lễ tân/ Bồi bàn): Nhận HTTP Request

# schemas.py (Menu/ Quy định): Ép kiểu dữ liệu trước khi truyền (Data Validation)
from fastapi import APIRouter, HTTPException
from typing import List
from core.easy_services import (is_wishlisted,find_customer,normalize_name,filter_products_by_category,coupon_exists, filter_available, cart_total, cheapest_product, lastest_order, order_message, 
                                classify_customer, active_users, lastest_order, 
                                 daily_revenue, hide_password, order_code, build_catalog, daily_report, related_products, detect_anomalies ) 
from api.schemas import (CouponInput, ProductCategoryInput, ProductInput, CartItem, ProductPriceInput, OrderStatusInput, TotalSpentInput, 
                         UserInput, Order_IDInput, TransactionInput, OrderCodeInput, NameInput, FindCustomerRequest, WishlistInput,
                          CatalogProductInput, TransactionsInput, RelatedProductInput, RelatedProductsRequest, OrdersInput ,DetectAnomaliesRequest )

router = APIRouter()

# API câu 1
@router.post("/api/products/available")
def api_filter_available(products: List[ProductInput]):
    # Chuyển đổi list các Pydantic Model thành list các dict
    products_list = [p.model_dump() for p in products]

    # Gọi hàm nghiệp vụ và trả kết quả
    filtered = filter_available(products_list)
    return filtered

# API câu 2
@router.post("/api/cart/total")
def api_cart_total(cart: List[CartItem]):
    cart_dict = [item.model_dump() for item in cart]

    total = cart_total(cart_dict)
    # Trả về dạng JSON
    return {"total": total}

# API câu 4
@router.post("/api/order/message")
def api_order_message(payload: OrderStatusInput):
    # Gọi hàm nghiệp vụ và trả kết quả
    message = order_message(payload.status)

    # JSON
    return {"message": message}
# API câu 13
@router.post("/api/customer/classify")
def api_classify_customer(payload: TotalSpentInput):
    # Gọi hàm nghiệp vụ và trả vê kết quả
    classification = classify_customer(payload.total_spent)
    return {"classification": classification}

# API câu 15
@router.post("/api/admin/users/active")
def api_get_active_users(user: List[UserInput]):
    # Chuyển đổi dữ liệu Pydantic thành list of Dictionaries thuần
    users_dict = [u.model_dump() for u in user]

    # Gọi hàm nghiệp vụ cốt lõi
    filtered_user = active_users(users_dict)

    # Trả về kết quả
    return {"active_users": filtered_user}

# API câu 16
@router.post("/api/orders/lastest")
def api_get_lastest_order(orders: List[Order_IDInput]):
    # Chuyển đổi dữ liệu Pydantic thành list of Dictionaries thuần
    orders_dict = [o.model_dump() for o in orders]

    # Gọi hàm nghiệp vụ cốt lõi
    lastest_order_result = lastest_order(orders_dict)

    # Trả về kết quả
    return({"lastest_order": lastest_order_result})

# API câu 17
@router.post("/api/transactions/daily_revenue")
def api_daily_revenue(transactions: List[TransactionInput]):
    # Chuyển đổi dữ liệu Pydantic thành list of Dictionaries thuần
    transaction_dict = [t.model_dump() for t in transactions]

    # Gọi hàm nghiệp vụ cốt lõi
    total_revenue = daily_revenue(transaction_dict)

    # Trả về kết quả
    return({"total_revenue": total_revenue})

# API câu 18
@router.post("/api/admin/users/hide_password")
def api_hide_password(users: List[UserInput]):
    # Chuyển đổi dữ liệu Pydantic thành list of Dictionaries thuần
    users_dict = [u.model_dump() for u in users]

    # Gọi hàm nghiêpj vụ cốt lõi
    hidden_password_users = hide_password(users_dict)

    # Trả về kết quả
    return {"users": hidden_password_users}

# API câu 19
@router.post("/api/orders/code")
def api_orders_code(payload: OrderCodeInput):
    # Gọi hàm nghiệp vụ cốt lõi
    order_code_result = order_code(payload.order_id)

    # Trả về kết quả
    return {"order_code": order_code_result}

# API câu 22
@router.post("/api/products/cheapest")
def api_cheapest_product(products: List[ProductPriceInput]):
    products_dict = [product.model_dump() for product in products]

    return cheapest_product(products_dict)

# API câu 24
@router.post("/api/coupons/check")
def api_coupon_exist(payload: CouponInput):
    # Gọi hàm nghiệp vụ cốt lõi
    result = coupon_exists(payload.code, payload.coupon_list)

    # Trả về kết quả
    return {"exists": result}


# API câu 25
@router.post("/api/products/filter_by_category")
def api_filter_products_by_category(products: List[ProductCategoryInput], category: str):
    product_dict = [product.model_dump() for product in products]
    return filter_products_by_category(product_dict, category)

# API câu 27
@router.post("/api/normalize/name")
def api_normalize_name(payload: NameInput):
    result = normalize_name(payload.name)

    # Trả về kết quả
    return {
        "normalize_name": result
    }

# API câu 31
@router.post("/api/find/customer")
def api_find_customer(request: FindCustomerRequest):
    result = find_customer(
        request.customers,
        request.phone
    )

    if result is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    # Trả về kết quả
    return {
        "customer": result
    }

# API câu 35: Kiểm tra sản phẩm có trong wishlist
@router.post("/api/wishlist/check", response_model=bool)
def api_is_wishlisted(payload: WishlistInput) -> bool:
    return is_wishlisted(payload.product_id, payload.wishlist)

# API câu 41: Xây dựng catalog sản phẩm theo id [Khó] (Tạo API) 
@router.post("/api/build_catalog")
def api_build_catalog(products: list[CatalogProductInput])-> dict:
    # Gọi hàm nghiệp vụ cốt lõi 
    product_dicts = []
    for product in products:
        product_dicts.append(product.model_dump())

    # Trả về kết quả 
    return build_catalog(product_dicts)

# API câu 43: Báo cáo kinh doanh theo ngày để tính tổng tiền, số đơn và avg
@router.post("/api/daily/report")
def api_daily_report(requests: list[TransactionsInput])-> dict: 
    reports = []
    for request in requests:
        reports.append(request.model_dump())

    # Trả về kết quả
    return daily_report(reports)

# API câu 44: Gợi ý sản phẩm liên quan 
@router.post("/api/related_products")
def api_related_products(request: RelatedProductsRequest):
    product_id = request.product_id
    products_list  = [p.model_dump() for p in request.products]
    limit = request.limit 

    # Gọi hàm nghiệp vụ và trả kết quả
    related = related_products(product_id, products_list, limit)
    return related 

# API câu 46: Phát hiện đơn hàng bất thường
@router.post("/api/detect_anomalies")
def api_detect_anomalies(request: DetectAnomaliesRequest):
    orders_list = [o.model_dump() for o in request.orders]
    threshold = request.threshold

    # Gọi hàm nghiệp vụ và trả về kết quả
    anomalies_orders = detect_anomalies(orders_list,threshold)
    return anomalies_orders