import graphene
from graphene_django import DjangoObjectType
from ..models import (
    LiveStream,
    LiveStreamProduct,
    LiveStreamComment,
    LiveStreamLike,
    种草Post,
    PostProduct,
    PostComment,
    PostLike,
    DistributionCommission,
    LiveStreamStats
)


class LiveStreamType(DjangoObjectType):
    class Meta:
        model = LiveStream
        fields = '__all__'


class LiveStreamProductType(DjangoObjectType):
    class Meta:
        model = LiveStreamProduct
        fields = '__all__'


class LiveStreamCommentType(DjangoObjectType):
    class Meta:
        model = LiveStreamComment
        fields = '__all__'


class LiveStreamLikeType(DjangoObjectType):
    class Meta:
        model = LiveStreamLike
        fields = '__all__'


class种草PostType(DjangoObjectType):
    class Meta:
        model = 种草Post
        fields = '__all__'


class PostProductType(DjangoObjectType):
    class Meta:
        model = PostProduct
        fields = '__all__'


class PostCommentType(DjangoObjectType):
    class Meta:
        model = PostComment
        fields = '__all__'


class PostLikeType(DjangoObjectType):
    class Meta:
        model = PostLike
        fields = '__all__'


class DistributionCommissionType(DjangoObjectType):
    class Meta:
        model = DistributionCommission
        fields = '__all__'


class LiveStreamStatsType(DjangoObjectType):
    class Meta:
        model = LiveStreamStats
        fields = '__all__'