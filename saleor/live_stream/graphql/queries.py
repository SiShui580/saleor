import graphene
from .types import (
    LiveStreamType,
    LiveStreamProductType,
    LiveStreamCommentType,
   种草PostType,
    PostProductType,
    PostCommentType,
    DistributionCommissionType,
    LiveStreamStatsType
)
from ..models import (
    LiveStream,
    LiveStreamProduct,
    LiveStreamComment,
   种草Post,
    PostProduct,
    PostComment,
    DistributionCommission,
    LiveStreamStats
)


class LiveStreamQueries(graphene.ObjectType):
    live_streams = graphene.List(LiveStreamType, is_active=graphene.Boolean(), is_published=graphene.Boolean())
    live_stream = graphene.Field(LiveStreamType, id=graphene.ID())
    live_stream_products = graphene.List(LiveStreamProductType, live_stream_id=graphene.ID())
    live_stream_comments = graphene.List(LiveStreamCommentType, live_stream_id=graphene.ID())
    
    种草_posts = graphene.List(种草PostType, is_published=graphene.Boolean())
    种草_post = graphene.Field(种草PostType, id=graphene.ID())
    post_products = graphene.List(PostProductType, post_id=graphene.ID())
    post_comments = graphene.List(PostCommentType, post_id=graphene.ID())
    
    distribution_commissions = graphene.List(DistributionCommissionType, referrer_id=graphene.ID(), status=graphene.String())
    live_stream_stats = graphene.Field(LiveStreamStatsType, live_stream_id=graphene.ID())

    def resolve_live_streams(self, info, is_active=None, is_published=None):
        queryset = LiveStream.objects.all()
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active)
        if is_published is not None:
            queryset = queryset.filter(is_published=is_published)
        return queryset.order_by('-start_time')

    def resolve_live_stream(self, info, id):
        return LiveStream.objects.get(pk=id)

    def resolve_live_stream_products(self, info, live_stream_id):
        return LiveStreamProduct.objects.filter(live_stream_id=live_stream_id).order_by('sort_order')

    def resolve_live_stream_comments(self, info, live_stream_id):
        return LiveStreamComment.objects.filter(live_stream_id=live_stream_id, parent__isnull=True).order_by('-created_at')

    def resolve_种草_posts(self, info, is_published=None):
        queryset = 种草Post.objects.all()
        if is_published is not None:
            queryset = queryset.filter(is_published=is_published)
        return queryset.order_by('-created_at')

    def resolve_种草_post(self, info, id):
        return 种草Post.objects.get(pk=id)

    def resolve_post_products(self, info, post_id):
        return PostProduct.objects.filter(post_id=post_id).order_by('sort_order')

    def resolve_post_comments(self, info, post_id):
        return PostComment.objects.filter(post_id=post_id, parent__isnull=True).order_by('-created_at')

    def resolve_distribution_commissions(self, info, referrer_id=None, status=None):
        queryset = DistributionCommission.objects.all()
        if referrer_id is not None:
            queryset = queryset.filter(referrer_id=referrer_id)
        if status is not None:
            queryset = queryset.filter(status=status)
        return queryset.order_by('-created_at')

    def resolve_live_stream_stats(self, info, live_stream_id):
        return LiveStreamStats.objects.get(live_stream_id=live_stream_id)