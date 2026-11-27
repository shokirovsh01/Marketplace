from celery import shared_task


@shared_task
def order_created_task(order_id, username):
    print(f'Заказ #{order_id} от {username} в оброботке')
    return f'Order #{order_id} processed'