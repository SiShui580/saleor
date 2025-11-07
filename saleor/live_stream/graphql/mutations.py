import graphene
from graphene_django import DjangoMutation
from .types import (
    LiveStreamType,
    LiveStreamProductType,
    LiveStreamCommentType,
    LiveStreamLikeType,
    种草PostType,
    PostProductType,
    PostCommentType,
    PostLikeType,
    DistributionCommissionType
)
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
from saleor.product.models import Product


class CreateLiveStream(graphene.Mutation):
    class Arguments:
        title = graphene.String(required=True)
        description = graphene.String()
        host_id = graphene.ID(required=True)
        start_time = graphene.DateTime(required=True)
        thumbnail = graphene.String()
        stream_url = graphene.String()

    live_stream = graphene.Field(LiveStreamType)

    def mutate(self, info, title, host_id, start_time, description=None, thumbnail=None, stream_url=None):
        live_stream = LiveStream.objects.create(
            title=title,
            description=description,
            host_id=host_id,
            start_time=start_time,
            thumbnail=thumbnail,
            stream_url=stream_url
        )
        # 创建直播统计
        LiveStreamStats.objects.create(live_stream=live_stream)
        return CreateLiveStream(live_stream=live_stream)


class UpdateLiveStream(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        title = graphene.String()
        description = graphene.String()
        start_time = graphene.DateTime()
        end_time = graphene.DateTime()
        is_active = graphene.Boolean()
        is_published = graphene.Boolean()
        thumbnail = graphene.String()
        stream_url = graphene.String()

    live_stream = graphene.Field(LiveStreamType)

    def mutate(self, info, id, **kwargs):
        live_stream = LiveStream.objects.get(pk=id)
        for key, value in kwargs.items():
            setattr(live_stream, key, value)
        live_stream.save()
        return UpdateLiveStream(live_stream=live_stream)


class DeleteLiveStream(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        LiveStream.objects.filter(pk=id).delete()
        return DeleteLiveStream(success=True)


class AddLiveStreamProduct(graphene.Mutation):
    class Arguments:
        live_stream_id = graphene.ID(required=True)
        product_id = graphene.ID(required=True)
        sort_order = graphene.Int()
        is_pinned = graphene.Boolean()

    live_stream_product = graphene.Field(LiveStreamProductType)

    def mutate(self, info, live_stream_id, product_id, sort_order=0, is_pinned=False):
        live_stream_product = LiveStreamProduct.objects.create(
            live_stream_id=live_stream_id,
            product_id=product_id,
            sort_order=sort_order,
            is_pinned=is_pinned
        )
        return AddLiveStreamProduct(live_stream_product=live_stream_product)


class RemoveLiveStreamProduct(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        LiveStreamProduct.objects.filter(pk=id).delete()
        return RemoveLiveStreamProduct(success=True)


class CreateLiveStreamComment(graphene.Mutation):
    class Arguments:
        live_stream_id = graphene.ID(required=True)
        user_id = graphene.ID(required=True)
        content = graphene.String(required=True)
        parent_id = graphene.ID()

    live_stream_comment = graphene.Field(LiveStreamCommentType)

    def mutate(self, info, live_stream_id, user_id, content, parent_id=None):
        live_stream_comment = LiveStreamComment.objects.create(
            live_stream_id=live_stream_id,
            user_id=user_id,
            content=content,
            parent_id=parent_id
        )
        # 更新直播评论数
        live_stream = live_stream_comment.live_stream
        live_stream.comments_count += 1
        live_stream.save()
        return CreateLiveStreamComment(live_stream_comment=live_stream_comment)


class LikeLiveStream(graphene.Mutation):
    class Arguments:
        live_stream_id = graphene.ID(required=True)
        user_id = graphene.ID(required=True)

    live_stream_like = graphene.Field(LiveStreamLikeType)

    def mutate(self, info, live_stream_id, user_id):
        live_stream_like, created = LiveStreamLike.objects.get_or_create(
            live_stream_id=live_stream_id,
            user_id=user_id
        )
        if created:
            # 更新直播点赞数
            live_stream = live_stream_like.live_stream
            live_stream.likes_count += 1
            live_stream.save()
        return LikeLiveStream(live_stream_like=live_stream_like)


class UnlikeLiveStream(graphene.Mutation):
    class Arguments:
        live_stream_id = graphene.ID(required=True)
        user_id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, live_stream_id, user_id):
        deleted_count, _ = LiveStreamLike.objects.filter(
            live_stream_id=live_stream_id,
            user_id=user_id
        ).delete()
        if deleted_count > 0:
            # 更新直播点赞数
            live_stream = LiveStream.objects.get(pk=live_stream_id)
            live_stream.likes_count -= deleted_count
            live_stream.save()
        return UnlikeLiveStream(success=deleted_count > 0)


class Create种草Post(graphene.Mutation):
    class Arguments:
        title = graphene.String(required=True)
        content = graphene.String(required=True)
        author_id = graphene.ID(required=True)
        is_published = graphene.Boolean()

    种草_post = graphene.Field(种草PostType)

    def mutate(self, info, title, content, author_id, is_published=True):
        种草_post = 种草Post.objects.create(
            title=title,
            content=content,
            author_id=author_id,
            is_published=is_published
        )
        return Create种草Post(种草_post=种草_post)


class Update种草Post(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        title = graphene.String()
        content = graphene.String()
        is_published = graphene.Boolean()

    种草_post = graphene.Field(种草PostType)

    def mutate(self, info, id, **kwargs):
        种草_post = 种草Post.objects.get(pk=id)
        for key, value in kwargs.items():
            setattr(种草_post, key, value)
        种草_post.save()
        return Update种草Post(种草_post=种草_post)


class Delete种草Post(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        种草Post.objects.filter(pk=id).delete()
        return Delete种草Post(success=True)


class AddPostProduct(graphene.Mutation):
    class Arguments:
        post_id = graphene.ID(required=True)
        product_id = graphene.ID(required=True)
        sort_order = graphene.Int()

    post_product = graphene.Field(PostProductType)

    def mutate(self, info, post_id, product_id, sort_order=0):
        post_product = PostProduct.objects.create(
            post_id=post_id,
            product_id=product_id,
            sort_order=sort_order
        )
        return AddPostProduct(post_product=post_product)


class RemovePostProduct(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        PostProduct.objects.filter(pk=id).delete()
        return RemovePostProduct(success=True)


class CreatePostComment(graphene.Mutation):
    class Arguments:
        post_id = graphene.ID(required=True)
        user_id = graphene.ID(required=True)
        content = graphene.String(required=True)
        parent_id = graphene.ID()

    post_comment = graphene.Field(PostCommentType)

    def mutate(self, info, post_id, user_id, content, parent_id=None):
        post_comment = PostComment.objects.create(
            post_id=post_id,
            user_id=user_id,
            content=content,
            parent_id=parent_id
        )
        # 更新帖子评论数
        post = post_comment.post
        post.comments_count += 1
        post.save()
        return CreatePostComment(post_comment=post_comment)


class LikePost(graphene.Mutation):
    class Arguments:
        post_id = graphene.ID(required=True)
        user_id = graphene.ID(required=True)

    post_like = graphene.Field(PostLikeType)

    def mutate(self, info, post_id, user_id):
        post_like, created = PostLike.objects.get_or_create(
            post_id=post_id,
            user_id=user_id
        )
        if created:
            # 更新帖子点赞数
            post = post_like.post
            post.likes_count += 1
            post.save()
        return LikePost(post_like=post_like)


class UnlikePost(graphene.Mutation):
    class Arguments:
        post_id = graphene.ID(required=True)
        user_id = graphene.ID(required=True)

    success = graphene.Boolean()

    def mutate(self, info, post_id, user_id):
        deleted_count, _ = PostLike.objects.filter(
            post_id=post_id,
            user_id=user_id
        ).delete()
        if deleted_count > 0:
            # 更新帖子点赞数
            post = 种草Post.objects.get(pk=post_id)
            post.likes_count -= deleted_count
            post.save()
        return UnlikePost(success=deleted_count > 0)


class CreateDistributionCommission(graphene.Mutation):
    class Arguments:
        order_id = graphene.ID(required=True)
        referrer_id = graphene.ID(required=True)
        amount = graphene.Decimal(required=True)
        rate = graphene.Decimal(required=True)
        status = graphene.String()

    distribution_commission = graphene.Field(DistributionCommissionType)

    def mutate(self, info, order_id, referrer_id, amount, rate, status="pending"):
        distribution_commission = DistributionCommission.objects.create(
            order_id=order_id,
            referrer_id=referrer_id,
            amount=amount,
            rate=rate,
            status=status
        )
        return CreateDistributionCommission(distribution_commission=distribution_commission)


class UpdateDistributionCommission(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        status = graphene.String()
        paid_at = graphene.DateTime()

    distribution_commission = graphene.Field(DistributionCommissionType)

    def mutate(self, info, id, **kwargs):
        distribution_commission = DistributionCommission.objects.get(pk=id)
        for key, value in kwargs.items():
            setattr(distribution_commission, key, value)
        distribution_commission.save()
        return UpdateDistributionCommission(distribution_commission=distribution_commission)


class LiveStreamMutations(graphene.ObjectType):
    create_live_stream = CreateLiveStream.Field()
    update_live_stream = UpdateLiveStream.Field()
    delete_live_stream = DeleteLiveStream.Field()
    add_live_stream_product = AddLiveStreamProduct.Field()
    remove_live_stream_product = RemoveLiveStreamProduct.Field()
    create_live_stream_comment = CreateLiveStreamComment.Field()
    like_live_stream = LikeLiveStream.Field()
    unlike_live_stream = UnlikeLiveStream.Field()
    
    create_种草_post = Create种草Post.Field()
    update_种草_post = Update种草Post.Field()
    delete_种草_post = Delete种草Post.Field()
    add_post_product = AddPostProduct.Field()
    remove_post_product = RemovePostProduct.Field()
    create_post_comment = CreatePostComment.Field()
    like_post = LikePost.Field()
    unlike_post = UnlikePost.Field()
    
    create_distribution_commission = CreateDistributionCommission.Field()
    update_distribution_commission = UpdateDistributionCommission.Field()