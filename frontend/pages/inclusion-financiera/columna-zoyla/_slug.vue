<template>
    <div class="nuxt-body">
        <div class="bg-blue-gradient" id="inclusion-financiera">
            <div class="container">
                <UsersMenu />
                <h1 class="title-xl text-center no-border mb-0">La Columna de zoyla</h1>
            </div>
        </div>
        <div class="bg-gray-gradient">
            <div class="container">
                <b-card  class="card-styling info complete mx-auto no-border card-zoyla mb-4">
                    <div class="img-card" :style="`background:url(${article.image}) no-repeat center;`" ></div>
                    <h3 class="text-center">
                        {{ article.title }}
                    </h3>
                    <b-card-text class="text-justify">
                        <p v-html="article.summary"></p>
                        <a :href="article.link" target="_blank" class="btn btn-global btn-blank-pink">Leer más</a> 
                    </b-card-text>
                </b-card>
            </div>
        </div>
    </div>
</template>

<script>
import UsersMenu from '@/components/Globals/UsersMenu.vue'
export default {
    components:{
        UsersMenu,
    },
    data() {
      return {
        article:{}
      }
    },
    async mounted(){     
        var slug = this.$route.params.slug;
        this.getZoilaArticle(slug);
        
   },
   filters:{
        truncate(value,length){
            length = length || 15;
            if (!value || typeof value !== "string") return "";
            if (value.length <= length) return value;
            return value.substring(0, length) + "...";
        }
    },
   methods:{
       async getZoilaArticle(slug){     
            this.$nextTick(() => {
                this.$nuxt.$loading.start()
            })
 
            this.article = await this.$axios.$get(`/zoyla/articles/${slug}`)

            this.$nuxt.$loading.finish()
             
       },
   }
}
</script>

<style lang="scss">
    .inclusion-f-header-container {
        max-width: 753px;
        margin: auto;
        @media screen and (min-width:601px)  and (max-width:900px) {
            max-width: 550px;
        }
        @media screen and (max-width:600px) {
            .banked-clients {
                padding-top: 1rem;
                gap: 1rem;
                display: flex;
                flex-direction: column;
            }
        }
    }
    .inclusion-f-header {
        position: relative;
        padding-top: 2rem;
        padding-bottom: 1rem;
        text-align: center;
        max-width: 650px;
        margin: auto;
        .title-xl {
            margin-top: 1rem;
        }
        p {
            font-weight: 500;
        }
    }
    .btn_expand {
        width: 55px;
        height:55px;
        border: 3px solid currentColor;
        border-radius: 50%;
        display: flex;
        justify-content:center;
        align-items:center;
        position: relative;
        margin: 2rem auto;
        color: #001D87;
        &__line {
            width: 4px;
            border-radius: 5px;
            height: 50%;
            background-color: currentColor;
            position:absolute;
            transition: .3s;
            &__1 {
                transform : rotate(-90deg);
                &.expanded {
                    transform : rotate(90deg);
                }
            }
            &__2 {
                &.expanded {
                    transform : rotate(90deg);
                }
            }
        }
    }
    .external-link {
        border-radius: 60px 5px;
        border: 2px solid #5BB3F3;
        padding: 40px 26px;
        a {
            color: #001D87;
            text-decoration: underline;
            font-family: 'Barlow';
            font-size: 12px;
            line-height: 1.4;
            text-align: center;
            display: block;
            font-weight: 600;
        }
    }
</style>