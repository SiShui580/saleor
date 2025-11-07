from django.db import models
from django.conf import settings
from saleor.product.models import Product
from saleor.account.models import User


class LiveStream(models.Model):
    """直播模型"""
    title = models.CharField(max_length=255, verbose_name="直播标题")
    description = models.TextField(blank=True, null=True, verbose_name="直播描述")
    host = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="hosted_streams", verbose_name="主播")
    start_time = models.DateTimeField(verbose_name="开始时间")
    end_time = models.DateTimeField(blank=True, null=True, verbose_name="结束时间")
    is_active = models.BooleanField(default=False, verbose_name="是否正在直播")
    is_published = models.BooleanField(default=False, verbose_name="是否已发布")
    thumbnail = models.URLField(blank=True, null=True, verbose_name="直播封面")
    stream_url = models.URLField(blank=True, null=True, verbose_name="直播流地址")
    viewers_count = models.IntegerField(default=0, verbose_name="观看人数")
    likes_count = models.IntegerField(default=0, verbose_name="点赞数")
    comments_count = models.IntegerField(default=0, verbose_name="评论数")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        verbose_name = "直播"
        verbose_name_plural = "直播"


class LiveStreamProduct(models.Model):
    """直播挂载商品模型"""
    live_stream = models.ForeignKey(LiveStream, on_delete=models.CASCADE, related_name="products", verbose_name="所属直播")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="live_streams", verbose_name="商品")
    sort_order = models.IntegerField(default=0, verbose_name="排序顺序")
    is_pinned = models.BooleanField(default=False, verbose_name="是否置顶")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "直播商品"
        verbose_name_plural = "直播商品"
        unique_together = ["live_stream", "product"]


class LiveStreamComment(models.Model):
    """直播评论模型"""
    live_stream = models.ForeignKey(LiveStream, on_delete=models.CASCADE, related_name="comments", verbose_name="所属直播")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="stream_comments", verbose_name="评论用户")
    content = models.TextField(verbose_name="评论内容")
    parent = models.ForeignKey("self", on_delete=models.CASCADE, blank=True, null=True, related_name="replies", verbose_name="父评论")
    likes_count = models.IntegerField(default=0, verbose_name="点赞数")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "直播评论"
        verbose_name_plural = "直播评论"


class LiveStreamLike(models.Model):
    """直播点赞模型"""
    live_stream = models.ForeignKey(LiveStream, on_delete=models.CASCADE, related_name="likes", verbose_name="所属直播")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="stream_likes", verbose_name="点赞用户")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="点赞时间")

    class Meta:
        verbose_name = "直播点赞"
        verbose_name_plural = "直播点赞"
        unique_together = ["live_stream", "user"]


class种草Post(models.Model):
    """种草帖子模型"""
    title = models.CharField(max_length=255, verbose_name="帖子标题")
    content = models.TextField(verbose_name="帖子内容")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts", verbose_name="作者")
    products = models.ManyToManyField(Product, through="PostProduct", related_name="posts", verbose_name="关联商品")
    likes_count = models.IntegerField(default=0, verbose_name="点赞数")
    comments_count = models.IntegerField(default=0, verbose_name="评论数")
    shares_count = models.IntegerField(default=0, verbose_name="分享数")
    is_published = models.BooleanField(default=True, verbose_name="是否已发布")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        verbose_name = "种草帖子"
        verbose_name_plural = "种草帖子"


class PostProduct(models.Model):
    """帖子关联商品模型"""
    post = models.ForeignKey(种草Post, on_delete=models.CASCADE, related_name="post_products", verbose_name="所属帖子")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="post_products", verbose_name="商品")
    sort_order = models.IntegerField(default=0, verbose_name="排序顺序")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "帖子商品"
        verbose_name_plural = "帖子商品"


class PostComment(models.Model):
    """帖子评论模型"""
    post = models.ForeignKey(种草Post, on_delete=models.CASCADE, related_name="comments", verbose_name="所属帖子")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="post_comments", verbose_name="评论用户")
    content = models.TextField(verbose_name="评论内容")
    parent = models.ForeignKey("self", on_delete=models.CASCADE, blank=True, null=True, related_name="replies", verbose_name="父评论")
    likes_count = models.IntegerField(default=0, verbose_name="点赞数")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    class Meta:
        verbose_name = "帖子评论"
        verbose_name_plural = "帖子评论"


class PostLike(models.Model):
    """帖子点赞模型"""
    post = models.ForeignKey(种草Post, on_delete=models.CASCADE, related_name="likes", verbose_name="所属帖子")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="post_likes", verbose_name="点赞用户")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="点赞时间")

    class Meta:
        verbose_name = "帖子点赞"
        verbose_name_plural = "帖子点赞"
        unique_together = ["post", "user"]


class DistributionCommission(models.Model):
    """分销佣金模型"""
    order = models.ForeignKey("order.Order", on_delete=models.CASCADE, related_name="commissions", verbose_name="所属订单")
    referrer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="earned_commissions", verbose_name="推荐人")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="佣金金额")
    rate = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="佣金比例(%)")
    status = models.CharField(max_length=20, choices=[
        ("pending", "待结算"),
        ("paid", "已结算"),
        ("cancelled", "已取消")
    ], default="pending", verbose_name="状态")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    paid_at = models.DateTimeField(blank=True, null=True, verbose_name="结算时间")

    class Meta:
        verbose_name = "分销佣金"
        verbose_name_plural = "分销佣金"


class LiveStreamStats(models.Model):
    """直播统计数据模型"""
    live_stream = models.OneToOneField(LiveStream, on_delete=models.CASCADE, related_name="stats", verbose_name="所属直播")
    total_viewers = models.IntegerField(default=0, verbose_name="总观看人数")
    peak_viewers = models.IntegerField(default=0, verbose_name="峰值观看人数")
    total_likes = models.IntegerField(default=0, verbose_name="总点赞数")
    total_comments = models.IntegerField(default=0, verbose_name="总评论数")
    total_shares = models.IntegerField(default=0, verbose_name="总分享数")
    total_product_clicks = models.IntegerField(default=0, verbose_name="商品总点击数")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        verbose_name = "直播统计"
        verbose_name_plural = "直播统计"