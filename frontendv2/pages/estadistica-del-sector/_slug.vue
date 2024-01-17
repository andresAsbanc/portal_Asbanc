<template>
  <div class="pt-5">
      <div class="template-info">
            <div class="breadcrump-base">
            <b-breadcrumb class="mt-2 mt-sm-4 container">
                <b-breadcrumb-item to="/">
                <b-icon icon="house-door" scale="1.25" shift-v="1.25" aria-hidden="true"></b-icon>            
                </b-breadcrumb-item>                
                <b-breadcrumb-item to="/estadisticas-del-sector">Estadisticas del sector</b-breadcrumb-item>
                <b-breadcrumb-item active>{{ information[0].seo_title}}</b-breadcrumb-item>
            </b-breadcrumb>
        </div>        
        <socialfloat :url="baseUrl+'/estadistica-del-sector/'+information[0].seo_url" :description="information[0].resume" :hashtags="information[0].seo_keyword" :titulo="information[0].title" class="social-templates mb-4 mb-sm-1 mt-sm-5 pt-sm-3"></socialfloat>
      <div class="container pt-4 pt-sm-0">
          <div class="row information stadistic">                           
             <information-templates :information="information"></information-templates>
          </div>
      </div>        
      </div>
  </div>
</template>

<script>
import socialfloat from '@/components/Globals/social-float'
import informationTemplates from '@/components/Globals/informationTemplates'
export default {
    components:{
        socialfloat,
        informationTemplates        
    },
    head() {
        if(this.information[0]){
            return {
            title: this.information[0].seo_title,
            meta: [
                { charset: 'utf-8' },
                {
                    hid: 'keywords',
                    name: 'keywords',
                    content: this.information[0].seo_keyword
                },
                { name: 'viewport', content: 'width=device-width, initial-scale=1' },
                {
                hid: 'description',
                name: 'description',
                content: this.information[0].seo_description
                },        
                { hid: 'og:type', 
                name: 'og:type', 
                content: 'blog'
                },
                { hid: 'og:url', 
                name: 'og:url', 
                content: this.baseUrl+'/noticia/'+this.information[0].seo_url
                },
                { hid: 'og:title', 
                name: 'og:title', 
                content: this.information[0].seo_title 
                },
                { hid: 'og:description', 
                name: 'og:description', 
                content: this.information[0].seo_description 
                },        
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image', 
                name: 'og:image', 
                property:'og:image',
                content: this.information[0].seo_image 
                },
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image', 
                name: 'og:image', 
                content: this.information[0].seo_image
                },    
                { hid: 'og:image', 
                name: 'og:image', 
                content: this.information[0].seo_image
                },    
                { hid: 'og:image', 
                prefix: 'og:http://ogp.me/ns#', 
                property:'og:image',
                content: '/images/seo_image.jpg'
                },   
                { hid: 'og:image', 
                name: 'og:image', 
                content: '/images/seo_image.jpg'
                },             
                { hid: 'og:image', 
                name: 'og:image', 
                content: '/images/seo_image.jpg'
                },
                {
                hid: 'og:image:secure_url',
                property: 'og:image:secure_url',
                content: this.information[0].seo_image
                },
                {
                hid: 'og:image:alt',
                property: 'og:image:alt',
                content: 'Asociación de Bancos del Perú'
                },
                {
                hid: 'twitter:title',
                name: 'twitter:title',
                content: this.information[0].seo_title
                },
                {
                hid: 'twitter:description',
                name: 'twitter:description',
                content: this.information[0].seo_description
                },
                {
                hid: 'twitter:image',
                name: 'twitter:image',
                content: this.information[0].seo_image
                },
                {
                hid: 'twitter:image:alt',
                name: 'twitter:image:alt',
                content: 'Asociación de Bancos del Perú'
                }       
            ], 
            }
        }
    },
    data(){
        return{
            info:[],    
            baseUrl:process.env.baseUrl,        
        }
    },
    async asyncData({ $axios, route }) {
        const information = await $axios.$get(`list-banking-reports/?seo_url=${route.params.slug}`)                             
        return { information }
    }, 
}
</script>

<style lang="scss">
iframe{
    border:0;
}
.information{
    .text-template{
        @media screen and (max-width:600px){
            padding:10px;
        }
        img{
            width:100%;
            height:auto;
        }
    }
}
.stadistic{
    .text-template{
        @media screen and (max-width:600px){
            padding:15px;
        }
    }
}
</style>