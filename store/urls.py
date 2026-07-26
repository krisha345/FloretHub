from django.contrib import admin
from django.urls import path
from store import views



urlpatterns = [
    path("", views.index, name='store'),
    path('', views.home, name='home'),
    path('category/<int:id>/', views.category_products, name='category_products'),
    path('flowers/', views.flowers, name='flowers'),
    path('login/', views.login_view, name='login'),
    path('occasions/', views.occasions, name='occasions'),
    path('bouquets/', views.bouquets, name='bouquets'),
    path('plants/', views.plants, name='plants2'),
    path('knowflower/', views.knowflower, name='knowflower'),
    # FOOTER SUPPORT PAGES
    path('customer-care/', views.customer_care, name='customer_care'),
    path('faq/', views.faq, name='faq'),
    path('shipping/', views.shipping, name='shipping'),
    path('returns/', views.returns, name='returns'),
    path('Fresh Flowers/', views.freshflowers, name='freshflowers'),
    path('bouquets/', views.bouquets, name='bouquets'), 
    # path('occasions/', views.occasions, name='occasions'),
    path('occasions/Wedding/', views.wedding, name='wedding'),
    path('occasions/birthday/', views.birthday, name='birthday'),
    path('occasions/Anniversary/', views.anniversary, name='anniversary'),
    path('occasions/sympathy/', views.sympathy, name='sympathy'),
    path('plants/Indoorplants/', views.indoorplants, name='indoorplants'),
    path('plants/Outdoorplants/', views.outdoorplants, name='outdoorplants'),
    path('plants/Equipment/', views.equipment, name='equipment'),
    path('reviews/', views.reviews, name='reviews'), 
    path('flowers/freshflowers/', views.freshflowers, name='freshflowers'),

    
    path("checkout/", views.checkout, name="checkout"),
    path("success/", views.success, name="success"),
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),
     path("cart/", views.cart_view, name="cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("place-order/", views.place_order, name="place_order"),
    path("success/", views.success, name="success"),
    path("admin-panel/dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("admin-panel/categories/",views.admin_categories, name="admin_categories" ),
    path('admin-panel/gallery/', views.admin_gallery, name='admin_gallery'),
    path('admin-panel/gallery/add/', views.admin_add_gallery, name='admin_add_gallery'),
     path("admin-panel/users/", views.admin_users,  name="admin_users"),
     path('admin-panel/customers/', views.customer_list, name='customer_list'),
    path('admin-panel/delivery/', views.delivery_list, name='delivery_list'),
    path("delivery/login/", views.delivery_login, name="delivery_login"),
    path("delivery/dashboard/", views.delivery_dashboard, name="delivery_dashboard"),
    path("admin-panel/users/view/<int:pk>/", views.admin_user_view, name="admin_user_view"),
    path("admin-panel/users/delete/<int:pk>/", views.admin_user_delete, name="admin_user_delete"),
     path( "admin-panel/orders/", views.admin_orders, name="admin_orders"),
     path( "admin-panel/orders/view/<int:order_id>/", views.view_order, name="view_order"),
     path("place-order/", views.place_order, name="place_order"),
    path("admin-panel/orders/delete/<int:order_id>/",views.delete_order,name="delete_order"),
    path("my-orders/", views.my_orders, name="my_orders"),
     path("admin-panel/refund-requests/", views.refund_requests, name="refund_requests"),
    path("admin-panel/refund/<int:order_id>/<str:action>/", views.handle_refund, name="handle_refund"),
    path("cancel-order/<int:order_id>/", views.cancel_order, name="cancel_order"),
    path("wallet/", views.wallet_view, name="wallet"),
    path("delivery/dashboard/", views.delivery_dashboard, name="delivery_dashboard"),
    path("delivery/update/<int:id>/", views.update_status, name="update_status"),
    path("admin-panel/orders/assign/<int:order_id>/",views.assign_delivery,name="assign_delivery"),
    path("delivery/out-for-delivery/<int:id>/", views.mark_out_for_delivery, name="mark_out_for_delivery"),
    path("track-order/", views.track_order, name="track_order"),
     path("admin-panel/feedback/", views.admin_feedback, name="admin_feedback"),
     path( "admin-panel/feedback/view/<int:pk>/", views.view_feedback, name="view_feedback"),
     path('admin-panel/feedback/reply/<int:id>/', views.reply_feedback, name='reply_feedback'),
     path( "admin-panel/feedback/delete/<int:pk>/", views.delete_feedback, name="delete_feedback"),
     path('add-feedback/', views.add_feedback, name='add_feedback'),
    path('feedbacks/', views.feedback_list, name='all_feedback'),
     path("admin-panel/datewise-report/", views.datewise_report, name="datewise_report"),
     path('datewise-report/excel/', views.datewise_excel, name='datewise_excel'),
     path('datewise-pdf/', views.datewise_pdf, name='datewise_pdf'),
     path("admin-panel/monthwise-report/", views.monthwise_report, name="monthwise_report"),
     path('admin-panel/monthwise-report/excel/',views.monthwise_excel,name='monthwise_excel'),
      path('monthwise-pdf/', views.monthwise_pdf, name='monthwise_pdf'),
     path("admin-panel/userwise-report/", views.userwise_report, name="userwise_report"),
     path("admin-panel/userwise-report/excel/",views.userwise_excel, name="userwise_excel"),
     path('userwise-pdf/', views.userwise_pdf, name='userwise_pdf'),
     path('productwise-report/', views.productwise_report, name='productwise_report'),
     path('productwise-report/excel/', views.productwise_excel, name='productwise_excel'),
     path('productwise-pdf/', views.productwise_pdf, name='productwise_pdf'),
    path( "admin-panel/orders/invoice/<int:order_id>/", views.generate_invoice,name="invoice"),
    # ===== CATEGORY CRUD =====
path("admin-panel/categories/", views.admin_categories, name="admin_categories"),
path("admin-panel/categories/add/", views.add_category, name="add_category"),
path("admin-panel/categories/edit/<int:pk>/", views.edit_category, name="edit_category"),
path("admin-panel/categories/delete/<int:pk>/", views.delete_category, name="delete_category"),
path('ajax/load-subcategories/', views.load_subcategories, name='load_subcategories'),

# ===== SUBCATEGORY CRUD =====
path("admin-panel/subcategories/", views.admin_subcategories, name="admin_subcategories"),
path("admin-panel/subcategories/add/", views.add_subcategory, name="add_subcategory"),
path("admin-panel/subcategories/edit/<int:pk>/", views.edit_subcategory, name="edit_subcategory"),
path("admin-panel/subcategories/delete/<int:pk>/", views.delete_subcategory, name="delete_subcategory"),
  path("admin-panel/products/", views.admin_products, name="admin_products"),
    path("admin-panel/products/add/", views.add_product, name="add_product"),
    path("admin-panel/products/edit/<int:pk>/", views.edit_product, name="edit_product"),
#     path("admin-panel/products/delete/<int:pk>/", views.delete_product, name="delete_product"),
path("admin-panel/products/delete/<int:pk>/",
     views.delete_product,
     name="delete_product"),

    path("admin-panel/ajax/load-subcategories/", views.load_subcategories, name="ajax_load_subcategories"),





# path( "admin-panel/orders/update/<int:order_id>/", views.admin_update_order_status, name="admin_update_order_status"),
  path("admin-panel/orders/update/<int:order_id>/",views.update_order_status, name="update_order_status"),

 path( "admin-panel/invoice/<int:order_id>/", views.generate_invoice, name="generate_invoice" ),

    path("create-order/", views.create_order, name="create_order"),
    path("verify-payment/", views.verify_payment, name="verify_payment"),

 path('product/<int:id>/', views.product_detail, name='product_detail'),
 path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
 path('buy-now/<int:id>/', views.buy_now, name='buy_now'),


path('feedbacks/', views.feedback_list, name='feedback_list'),
path('feedback/add/', views.add_feedback, name='add_feedback'),

path('place-order/', views.place_order, name='place_order'),
# path("order-success/", views.success, name="order_success"),
path("success/", views.success, name="success"),


    
    

    


]


