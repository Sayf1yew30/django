from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import POST
from .telegram import telegramga_yuborish

@receiver(post_save, sender=POST)
def yangi_post_xabari(sender, instance, created, **kwargs):
    if created:  # Faqat yangi post yaratilganda (tahrirlanganda emas)
        xabar = (
            f"📢 <b>Saytda yangi maqola joylandi!</b>\n\n"
            f"📌 <b>Sarlavha:</b> {instance.sarlavha}\n"
            f"📝 <b>Matn:</b> {instance.matn[:150]}..."
        )
        telegramga_yuborish(xabar, instance.rasm if instance.rasm else None)
