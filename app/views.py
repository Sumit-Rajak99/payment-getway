from django.shortcuts import render, redirect
from django.forms.models import model_to_dict
from app.models import *
import razorpay


def landing(request):
    return render(request, 'landing.html')



def add_cart(request):
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')
        color = request.POST.get('color')
        quantity = request.POST.get('quantity')
        price = request.POST.get('price')
        category = request.POST.get('category')
        image = request.FILES.get('image')

        Product.objects.create(
            name=name,
            description=description,
            color=color,
            quantity=quantity,
            price=price,
            category=category,
            image=image
        )

        return redirect('show_product')

    return render(request, 'add_cart.html')



def show_product(request):
    data = Product.objects.all()
    return render(request, 'show_product.html', {'data': data})



def cart(request, pk):
    cart = request.session.get('cart', [])

    if pk not in cart:
        cart.append(pk)

    request.session['cart'] = cart

    data = Product.objects.all()
    return render(request, 'show_product.html', {'data': data})


def show_all_cart(request):
    all_cart = []
    cart = request.session.get('cart', [])

    total_ammount = 0   

    for i in cart:
        data = Product.objects.get(id=i)
        d_data = model_to_dict(data)

        p = d_data['price']
        q = d_data['quantity']

        total_ammount += p * q   

        all_cart.append(d_data)

    return render(request, 'Show_all_cart.html', {
        'all_cart': all_cart,
        'price': total_ammount,
         
    })
    
def payment(req):
    if req.method == "POST":
            t_amount = int(req.POST.get('amount'))
            amount = t_amount * 100
            
            # client = razorpay.Client(auth=("YOUR_ID", "YOUR_SECRET"))

            # DATA = {
            #     "amount": 50000,
            #     "currency": "INR",
            #     "receipt": "receipt#1",
            #     "notes": {
            #         "key1": "value3",
            #         "key2": "value2"
            #     }
            # }
            # client.order.create(data=DATA)
            
            
            
            client = razorpay.Client(auth=("rzp_test_pr99iascS1WRtU", "UTDIzPGwICnAssu3Q3lk7zUi"))
            DATA = {
                    "amount": amount,
                    "currency": "INR",
                    "receipt": "receipt#1",
                    }
            
            payment = client.order.create(data=DATA)
            print(payment)
            # {
                # 'id': 'order_STN68xTvRtGUW7', 
                # 'entity': 'order', 
                # 'amount': 4051200, 
                # 'amount_paid': 0,
                # 'attempts': 0, 
                # 'currency': 'INR', 
                # 'amount_due': 4051200, 
                # 'created_at': 1773986032, 
                # 'notes': [], 'offer_id': None, 
                # 'receipt': 'receipt#1', 
                # 'status': 'created'
            #  }
            Oreder_History.objects.create(order_id=payment.get('id'),amount=payment.get('amount'))
            all_cart = []
            cart = req.session.get('cart', [])

            total_ammount = 0   

            for i in cart:
                data = Product.objects.get(id=i)
                d_data = model_to_dict(data)

                p = d_data['price']
                q = d_data['quantity']

                total_ammount += p * q   

                all_cart.append(d_data)

            return render(req, 'Show_all_cart.html', {
                'all_cart': all_cart,
                'price': total_ammount,
                'payment': payment
                
            })
            
def paymentstatus(req):
    if req.method=="POST": 
        d = req.POST
        print(d)
        # QueryDict: {'csrfmiddlewaretoken': ['QC2sAYA244POvSl3wgr5eiEFWNBgUHHPCE4i32DmtDI5XoTwjOVhhIxR9yWYBEIJ'], 
        #             'hidden': [''], 
        #             'razorpay_payment_id': ['pay_STNwJeNcEvmP8o'], 
        #             'razorpay_order_id': ['order_STNw9VarYFQFBi'], 
        #             'razorpay_signature': ['677d1eff310414077ba1b6a45a4f39525f12e6b5311add0739dc1b2c023215cc']}>
        old_order_id = req.POST.get('razorpay_order_id')
        print(old_order_id)
        old_data = Oreder_History.objects.get(order_id = old_order_id)
        old_data.razorpay_transaction_id= req.POST.get('razorpay_payment_id')
        old_data.payment_status = True
        old_data.save()
        return render(req,'success.html')
        
        