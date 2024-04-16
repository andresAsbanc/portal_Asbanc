<template>
    <div>
        <CommentTextarea :id-post="idPost" @updatePostComments="getPostComments(idPost)" />
        <ul class="foro-list-comment">
            <li v-for="(item, i) in comments">
                <h6>
                    <span v-if="item.name">{{item.name}} - </span>
                    <span>{{$moment(item.updated_at, "YYYY-MM-DD hh:mm:ss").fromNow()}}</span>
                </h6>
                <p>{{ item.body }}</p>
                <div class="interactions">
                    <a @click="addPostLike(item.id)">
                        <b-icon  :icon="item.likes == 0 ? 'heart' : 'heart-fill'" />
                        {{ item.likes }}
                    </a>
                    <a  v-show="false" @click="showCommentSection(item.id)">
                        <img src="/images/icon-comment.png"> Responder
                    </a>
                </div>
                <CommentTextarea  v-show="item.loadComments" :id-post="idPost" :id-comment-parent="item.id" />
                <ul v-show="false" v-if="item.child_comments != null">
                    <li v-for="(a, i) in item.child_comments">
                        <h6>{{a.author}} - <span>{{$moment(a.updated_at, "YYYY-MM-DD hh:mm:ss").fromNow()}}</span></h6>
                        <p >{{a.body}}</p>
                        <div class="interactions">
                            <a>
                                <b-icon  :icon="a.likes == 0 ? 'heart' : 'heart-fill'" />{{ a.likes }}
                            </a>
                            <a v-show="false"><img src="/images/icon-comment.png"> Responder</a>
                        </div>
                        <ul v-if="a.child_comments != null">
                            <li v-for="(b, i) in a.child_comments">
                                <h6>{{b.author}} - <span>Hace {{ b.updated_at }}</span></h6>
                                <p>{{ b.body }}</p>
                                <div class="interactions">
                                    <a><b-icon  :icon="b.likes == 0 ? 'heart' : 'heart-fill'" />{{ b.likes }}</a>
                                    <a><img src="/images/icon-comment.png"> Responder</a>
                                </div>
                            </li>
                        </ul>
                    </li>
                </ul>
            </li>
        </ul>
    </div>
</template>
<script>
    import CommentTextarea from '@/components/Globals/CommentTextarea.vue'
    export default {
        components:{
            CommentTextarea,
        },
        props:{
            idPost: Number
        }, 
        data() {
            return {
                comments:[],
                list: [
                    {
                        name: 'Yasmin Andia',
                        lastTime: '7 meses',
                        content: 'Lorem Ipsum is simply dummy text of the printing and typesetting industry.',
                        likes: 8,
                        comments: [
                            {
                                name: 'Person 1',
                                lastTime: '7 meses',
                                content: 'Lorem Ipsum is simply dummy text of the printing and typesetting industry.',
                                likes: 5,
                                comments: [
                                    {
                                        name: 'Person 2',
                                        lastTime: '7 meses',
                                        content: 'Lorem Ipsum is simply dummy text of the printing and typesetting industry.',
                                        likes: 0,
                                        comments: null
                                    }
                                ]
                                
                            },
                            {
                                name: 'Person 1',
                                lastTime: '7 meses',
                                content: 'Lorem Ipsum is simply dummy text of the printing and typesetting industry.',
                                likes: 5,
                                comments: null
                                
                            }
                        ],
                    },
                    {
                        name: 'Juan Garcia',
                        lastTime: '7 meses',
                        content: 'Lorem Ipsum is simply dummy text of the printing and typesetting industry.',
                        likes: 16,
                        comments: null
                    }
                ]
            }
        },
        async mounted(){     
           
            this.getPostComments(this.idPost);
                
        },
        methods:{
            async getPostComments(idPost){     
                this.$nextTick(() => {
                    this.$nuxt.$loading.start()
                })
               
                this.isEmpty = false;        
  
                this.comments = await this.$axios.$get(`/posts/${idPost}/comments`)

                var dataComments = {
                    id: idPost, 
                    totalComments: this.comments.length 
                };
                this.$emit("updateCommentsCount", dataComments)

                this.comments.map(obj => ({ ...obj, loadComments: false }))

                this.$nuxt.$loading.finish()
            },
            async addPostLike(idComment){
                self = this;
                this.$axios.$patch(`/posts/comments/${idComment}/add_like/`).then(function(response){                        
                    if(response){                
                        var totalLikes = response.likes;
                        self.setLikesCount(idComment, totalLikes);

                    }         
                });       
            },
            async setLikesCount(idComment, totalLikes){

                this.comments =  this.comments.map(obj => {
                    if (obj.id === idComment) {
                        return { ...obj, likes: totalLikes};
                    }
                    return obj;
                });

            },

            async showCommentSection(idParent){

                this.comments =  this.comments.map(obj => {
                    if (obj.id === idParent) {
                        return { ...obj, loadComments: !obj.loadComments };
                    }
                    return obj;
                });

            },
             
        }
    }
</script>