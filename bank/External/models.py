from django.db import models

class AccountInfo(models.Model):
    account_name = models.CharField(max_length=100)
    account_password = models.CharField(max_length=100)
    account_balance = models.DecimalField(max_digits=10, decimal_places=2)
    account_status = models.CharField(max_length=50)

# Create your models here.

class  UnlockApplication(models.Model):
    account=models.ForeignKey(
        AccountInfo,
        on_delete=models.CASCADE,
        related_namw="unlock_applications",
        verbose_name="申请解锁的账户"
    )
    apply_reason = models.TextField(verbose_name="解锁申请理由")
    apply_time = models.DateTimeField(auto_now_add=True, verbose_name="申请时间")
    AUDIT_STATUS = (
        ("pending", "待审核"),   
        ("approved", "审核通过"),
        ("rejected", "审核驳回"),
    )
    audit_status = models.CharField(
        max_length=20,
        choices=AUDIT_STATUS,
        default="pending",  
        verbose_name="审核状态"
    )
    audit_time = models.DateTimeField(null=True, blank=True, verbose_name="审核时间")
    class Meta:
        verbose_name = "账户解锁申请"
        verbose_name_plural = "账户解锁申请"
        ordering = ["-apply_time"]
def save(self, *args, **kwargs):
    if self.audit_status == "approved" and not self.audit_time:
            self.audit_time = timezone.now() 
            self.account.account_status = "1"
            self.account.save() 
    elif self.audit_status in ["rejected"] and not self.audit_time:
            self.audit_time = timezone.now()
            super().save(*args, **kwargs)