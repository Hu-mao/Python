from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.contrib.auth.models import Group, Permission


@receiver(post_migrate)
def create_readers_group(sender, **kwargs):
    if sender.name != 'library':
        return

    group, created = Group.objects.get_or_create(name='Читачі')

    permission = Permission.objects.get(
        codename='view_book',
        content_type__app_label='library'
    )

    group.permissions.set([permission])