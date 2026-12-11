import requests
from django.conf import settings

def send_payment_request(amount, description, callback_url, order_id):
    """ارسال درخواست به زرین‌پال (حالت تست)"""
    url = "https://sandbox.zarinpal.com/pg/v4/payment/request.json"
    data = {
        "merchant_id": settings.ZARINPAL_MERCHANT_ID,
        "amount": amount,
        "description": description,
        "callback_url": callback_url,
        "metadata": {"order_id": str(order_id)}
    }
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    try:
        response = requests.post(url, json=data, headers=headers)
        result = response.json()
        if result.get('data') and result['data'].get('authority'):
            return True, result['data']['authority']
        else:
            return False, result.get('errors', 'خطای نامشخص')
    except Exception as e:
        return False, str(e)

def verify_payment(authority, amount):
    """تایید پرداخت بعد از بازگشت از زرین‌پال"""
    url = "https://sandbox.zarinpal.com/pg/v4/payment/verify.json"
    data = {
        "merchant_id": settings.ZARINPAL_MERCHANT_ID,
        "amount": amount,
        "authority": authority
    }
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    try:
        response = requests.post(url, json=data, headers=headers)
        result = response.json()
        if result.get('data') and result['data'].get('code') == 100:
            return True, result['data'].get('ref_id')
        else:
            return False, result.get('errors', 'خطای تایید')
    except Exception as e:
        return False, str(e)
