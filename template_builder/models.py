import datetime
from typing import Optional
from uuid import uuid4

from django.conf import settings
from django.contrib.postgres.indexes import BTreeIndex, GinIndex
from django.db import models
from django.utils import timezone

from saleor.core.db.fields import SanitizedJSONField
from saleor.core.models import ModelWithMetadata
from saleor.core.utils.editorjs import clean_editor_js


class ProductTemplate(ModelWithMetadata):
    """Model for product templates."""
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, allow_unicode=True)
    description = SanitizedJSONField(blank=True, null=True, sanitizer=clean_editor_js)
    template_data = SanitizedJSONField(blank=True, null=True, sanitizer=clean_editor_js)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            *ModelWithMetadata.Meta.indexes,
            GinIndex(fields=["name", "slug"], opclasses=["gin_trgm_ops"] * 2, name="pt_name_slug_gin"),
            BTreeIndex(fields=["created_at"], name="pt_created_at_idx"),
            BTreeIndex(fields=["updated_at"], name="pt_updated_at_idx"),
        ]

    def __str__(self) -> str:
        return self.name


class MarketingCampaign(ModelWithMetadata):
    """Model for marketing campaigns."""
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, allow_unicode=True)
    description = SanitizedJSONField(blank=True, null=True, sanitizer=clean_editor_js)
    campaign_data = SanitizedJSONField(blank=True, null=True, sanitizer=clean_editor_js)
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            *ModelWithMetadata.Meta.indexes,
            GinIndex(fields=["name", "slug"], opclasses=["gin_trgm_ops"] * 2, name="mc_name_slug_gin"),
            BTreeIndex(fields=["start_date", "end_date"], name="mc_date_idx"),
            BTreeIndex(fields=["created_at"], name="mc_created_at_idx"),
            BTreeIndex(fields=["updated_at"], name="mc_updated_at_idx"),
            BTreeIndex(fields=["is_active"], name="mc_is_active_idx"),
        ]

    def __str__(self) -> str:
        return self.name

    @property
    def is_running(self) -> bool:
        """Check if the campaign is currently running."""
        if not self.is_active:
            return False
        now = timezone.now()
        if self.start_date and now < self.start_date:
            return False
        if self.end_date and now > self.end_date:
            return False
        return True
