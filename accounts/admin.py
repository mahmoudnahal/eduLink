from django.contrib import admin

from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "is_approved", "specialization")
    list_filter = ("role", "is_approved")
    search_fields = ("user__username", "specialization")
    actions = ["approve_tutors"]

    @admin.action(description="Approve selected tutors")
    def approve_tutors(self, request, queryset):
        count = queryset.filter(role=Profile.Role.TUTOR).update(is_approved=True)
        self.message_user(request, f"{count} tutor(s) approved.")