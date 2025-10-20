import os
import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views import View
from .models import Payment
from django.core.mail import send_mail
from django.conf import settings

CHAPA_SECRET_KEY = os.getenv("CHAPA_SECRET_KEY")
CHAPA_BASE_URL = "https://api.chapa.co/v1"

class InitiatePaymentView(View):
    def post(self, request, *args, **kwargs):
        import json
        data = json.loads(request.body)

        booking_reference = data.get("booking_reference")
        amount = data.get("amount")
        email = data.get("email")
        first_name = data.get("first_name", "")
        last_name = data.get("last_name", "")

        headers = {
            "Authorization": f"Bearer {CHAPA_SECRET_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "amount": str(amount),
            "currency": "ETB",
            "email": email,
            "first_name": first_name,
            "last_name": last_name,
            "tx_ref": booking_reference,
            "callback_url": "http://localhost:8000/api/verify-payment/"
        }

        response = requests.post(f"{CHAPA_BASE_URL}/transaction/initialize", json=payload, headers=headers)
        result = response.json()

        if response.status_code == 200 and result.get("status") == "success":
            Payment.objects.create(
                booking_reference=booking_reference,
                amount=amount,
                email=email,
                status="Pending",
                transaction_id=result["data"]["tx_ref"]
            )
            return JsonResponse({
                "payment_url": result["data"]["checkout_url"],
                "message": "Payment initiated successfully"
            })
        else:
            return JsonResponse({
                "error": "Failed to initiate payment",
                "details": result
            }, status=400)

class VerifyPaymentView(View):
    def get(self, request, *args, **kwargs):
        import json
        from django.core.mail import send_mail

        tx_ref = request.GET.get("tx_ref")

        headers = {
            "Authorization": f"Bearer {CHAPA_SECRET_KEY}",
        }

        response = requests.get(f"{CHAPA_BASE_URL}/transaction/verify/{tx_ref}", headers=headers)
        result = response.json()

        try:
            payment = Payment.objects.get(transaction_id=tx_ref)
        except Payment.DoesNotExist:
            return JsonResponse({"error": "Transaction not found"}, status=404)

        if result["status"] == "success" and result["data"]["status"] == "success":
            payment.status = "Completed"
            payment.save()

            # Send confirmation email (in production use Celery)
            send_mail(
                "Booking Payment Confirmation",
                f"Dear user, your payment for booking {payment.booking_reference} was successful.",
                settings.DEFAULT_FROM_EMAIL,
                [payment.email],
                fail_silently=False,
            )

            return JsonResponse({"message": "Payment verified successfully", "status": "Completed"})
        else:
            payment.status = "Failed"
            payment.save()
            return JsonResponse({"message": "Payment verification failed", "status": "Failed"})
