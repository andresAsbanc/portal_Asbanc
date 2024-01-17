<template>
  <div class="pt-5">
      <loading-template v-if="loading" template="news" class="mt-5 pt-5"></loading-template>
      <div class="template-info">
            <div class="breadcrump-base">
            <b-breadcrumb class="mt-sm-4 container">
                <b-breadcrumb-item to="/">
                <b-icon icon="house-door" scale="1.25" shift-v="1.25" aria-hidden="true"></b-icon>            
                </b-breadcrumb-item>                           
                <b-breadcrumb-item to="/usuarios">Usuarios</b-breadcrumb-item>
                <b-breadcrumb-item v-for="bank in banked" :key="bank.id" active>{{ bank.title}}</b-breadcrumb-item>
            </b-breadcrumb>
        </div>
    
        <div v-for="bank in banked" :key="bank.id" v-if="bank.seo_url == $route.params.slug">        
            <socialfloat :url="baseUrl+'/usuario/'+bank.seo_url" :description="bank.resume" :hashtags="bank.seo_keyword" :titulo="bank.title" :class="banked[0].related_content || banked[0].template == '8' ? 'float-socials news-socialmedia mb-3 mb-sm-1 mt-4 mt-sm-5 mt-md-1 mt-lg-5 pt-sm-3':'mt-5'"></socialfloat>            
        </div>
        <div class="container container-fluid-news pl-5 date-new" :class="banked[0].related_content || banked[0].template == '8' ? 'pink-related':''">
            <span class="t-pink pl-lg-2"  v-for="bank in banked" :key="bank.id" v-if="bank.seo_url == $route.params.slug">{{ $moment(bank.register_date).format('DD [de] MMMM [de] YYYY') }}</span>                
        </div>
        <div class="container title-related-row">
            <div class="row " v-if="banked[0].related_content || banked[0].template == '8'">
                <div class="col-12 col-lg-8">
                    <h1 class="title-related t-barlow-bold" > {{ banked[0].title}}</h1>          
                </div>
            <div class="col-12 col-lg-4"></div>
        </div>
        </div>
        <div class="container-fluid container-fluid-news row">             
            <client-only>                
                <information-templates  :class="banked[0].related_content || banked[0].template == '8' ? 'col-12 col-lg-8 content-news pb-4 pr-lg-5':''" class="container" :information="banked"></information-templates>      
                <interest-info url="usuario" v-if="banked[0].related_content || banked[0].template == '8'" class="col-12 col-lg-5" :items="interestNews"></interest-info>
            </client-only>
        </div>
      
      </div>
  </div>
</template>

<script>
import socialfloat from '@/components/Globals/social-float'
import videoPlayer from '@/components/Globals/VideoPlayer'
import informationTemplates from '@/components/Globals/informationTemplates'
import interestInfo from '@/components/Globals/interestInfo'
import loadingTemplate from '@/components/Loading'
export default {
    components:{
        socialfloat,
        videoPlayer,
        informationTemplates,
        interestInfo,
        loadingTemplate
    },
    head() {
        if(this.banked[0]){
            return {
            title: this.banked[0].title,
            meta: [
                { charset: 'utf-8' },
                { name: 'viewport', content: 'width=device-width, initial-scale=1' },
                {
                    hid: 'keywords',
                    name: 'keywords',
                    content: this.banked[0].seo_keyword
                },
                {
                hid: 'description',
                name: 'description',
                content: this.banked[0].seo_description
                },        
                { hid: 'og:type', 
                name: 'og:type', 
                content: 'Article'
                },
                { hid: 'og:url', 
                name: 'og:url', 
                content: this.baseUrl+'/usuario/'+this.banked[0].seo_url
                },
                { hid: 'og:title', 
                name: 'og:title', 
                content: this.banked[0].title 
                },
                { hid: 'og:description', 
                name: 'og:description', 
                content: this.banked[0].seo_description 
                },        
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image', 
                name: 'og:image', 
                property:'og:image',
                content: this.banked[0].seo_image 
                },
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image', 
                name: 'og:image', 
                content: this.banked[0].seo_image
                },    
                { hid: 'og:image', 
                name: 'og:image', 
                content: this.banked[0].seo_image
                },    
                { hid: 'og:image', 
                prefix: 'og:http://ogp.me/ns#', 
                property:'og:image',
                content: this.banked[0].seo_image
                },   
                { hid: 'og:image', 
                name: 'og:image', 
                content: this.banked[0].seo_image
                },                     
                {
                hid: 'og:image:secure_url',
                property: 'og:image:secure_url',
                content: this.banked[0].file || this.banked[0].url
                },
                {
                hid: 'og:image:alt',
                property: 'og:image:alt',
                content: 'Asbanc'
                },
                {
                hid: 'twitter:title',
                name: 'twitter:title',
                content: this.banked[0].title
                },
                {
                hid: 'twitter:description',
                name: 'twitter:description',
                content: this.banked[0].seo_description
                },
                {
                hid: 'twitter:image',
                name: 'twitter:image',
                content: this.banked[0].seo_image
                },
                {
                hid: 'twitter:image:alt',
                name: 'twitter:image:alt',
                content: this.banked[0].title
                } 
            ], 
            }
        }
    },
    data(){
        return{
            banked:[],
            baseUrl: process.env.baseUrl
        }
    },
    async asyncData({ $axios, route }) {
        const banked = await $axios.$get(`/banked/tips/?seo_url=${route.params.slug}`)                             
        const interestNews = await $axios.$get(`/banked/tips/?avoid_seo_url=${route.params.slug}`)     
        return { banked,interestNews }
    },
}
</script>

<style>

</style>