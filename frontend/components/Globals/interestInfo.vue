<template>
    <div class="bg-gray-side-new d-flex flex-column">
        <client-only>
            <h4 class="t-blue font-weight-bold barlow text-center">Artículos de interés</h4>  
         <b-card-group  v-if="screenWidth > 800" class="d-flex flex-column mx-auto">
            <b-card v-for="data in items.slice(0,3)" :key="data.id" class="card-styling one-line">      
                <div class="hardcode-img-card" >
                    <div class="img-card" v-if="data.horizontal_image" :style="`background-image:url(${data.horizontal_image})`"></div>                        
                    <div class="img-card" v-else-if="data.type == 'IMAGE'" :style="`background-image:url(${data.file})`"></div>                                        
                    <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
                    <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
                    :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
                    </iframe>
                </div>
                <h3>{{data.title | truncate(100)}}</h3>                        
                <b-card-text v-if="data.description">
                        {{data.description | truncate(100)}}
                </b-card-text>                
                <b-card-text v-else>
                        {{data.text | truncate(100)}}
                </b-card-text>                        
                <NuxtLink :to="`/${url}/${data.seo_url}`" class="btn btn-global btn-blank-pink" >Leer más</NuxtLink>                        
            </b-card>     
        </b-card-group>               
        <b-card-group  v-else-if="screenWidth > 768 && screenWidth < 800" class="d-flex flex-column mx-auto">
            <b-card v-for="data in items.slice(0,3)" :key="data.id" class="card-styling one-line">      
                <div class="hardcode-img-card" >
                    <div class="img-card" v-if="data.horizontal_image" :style="`background-image:url(${data.horizontal_image})`"></div>                        
                    <div class="img-card" v-else-if="data.type == 'IMAGE'" :style="`background-image:url(${data.file})`"></div>                                        
                    <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
                    <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
                    :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
                    </iframe>
                </div>
                <h3>{{data.title | truncate(100)}}</h3>                        
                <b-card-text v-if="data.description">
                        {{data.description | truncate(100)}}
                </b-card-text>                
                <b-card-text v-else>
                        {{data.text | truncate(100)}}
                </b-card-text>                        
                <NuxtLink :to="`/${url}/${data.seo_url}`" class="btn btn-global btn-blank-pink" >Leer más</NuxtLink>                        
            </b-card>     
        </b-card-group> 
        <VueSlickCarousel v-else-if="screenWidth > 801 && screenWidth < 900" class="pt-4 mb-4" v-bind="slickOptions">                            
                <b-card v-for="data in items.slice(0,3)" :key="data.id" class="card-styling">      
                <div class="hardcode-img-card" >                        
                    <div class="img-card" v-if="data.horizontal_image" :style="`background-image:url(${data.horizontal_image})`"></div>                        
                    <div class="img-card" v-else-if="data.type == 'IMAGE'" :style="`background-image:url(${data.file})`"></div>                                        
                    <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
                    <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
                    :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
                    </iframe>
                </div>
                <h3>{{data.title | truncate(100)}}</h3>                        
                <b-card-text v-if="data.description">
                        {{data.description | truncate(100)}}
                </b-card-text>                
                <b-card-text v-else>
                        {{data.text | truncate(100)}}
                </b-card-text>                        
                <NuxtLink :to="`/${url}/${data.seo_url}`" class="btn btn-global btn-blank-pink" >Leer más</NuxtLink>                        
            </b-card>                            
        </VueSlickCarousel>              
        <VueSlickCarousel v-else class="pt-4 mb-4" v-bind="slickOptions">                            
                <b-card v-for="data in items.slice(0,3)" :key="data.id" class="card-styling">      
                <div class="hardcode-img-card" >                        
                    <div class="img-card" v-if="data.horizontal_image" :style="`background-image:url(${data.horizontal_image})`"></div>                        
                    <div class="img-card" v-else-if="data.type == 'IMAGE'" :style="`background-image:url(${data.file})`"></div>                                        
                    <video-player class="videoCard" v-else-if="data.type == 'VIDEO'" :srcVideo="data.file"></video-player>
                    <iframe controls="0" v-else-if="data.type == 'URL'  && data.url != ''"  class="videoCard" width="420" height="250"
                    :src="data.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
                    </iframe>
                </div>
                <h3>{{data.title | truncate(100)}}</h3>                        
                <b-card-text v-if="data.description">
                        {{data.description | truncate(100)}}
                </b-card-text>                
                <b-card-text v-else>
                        {{data.text | truncate(100)}}
                </b-card-text>                        
                <NuxtLink :to="`/${url}/${data.seo_url}`" class="btn btn-global btn-blank-pink" >Leer más</NuxtLink>                        
            </b-card>                            
        </VueSlickCarousel> 
        </client-only>            
    </div>  
</template>

<script>
import NuxtSSRScreenSize from 'nuxt-ssr-screen-size'
import videoPlayer from '@/components/Globals/VideoPlayer'
export default {
    mixins: [NuxtSSRScreenSize.NuxtSSRScreenSizeMixin],
    props:{
        title:String,
        items:Object,
        url:String
    },
    data(){
        return{
            screenWidth:'',
            slickOptions: {
                    dots: true,
                    focusOnSelect: true,
                    infinite: true,                               
                    speed: 500,        
                    slidesToShow: 1,
                    slidesToScroll: 1,           
                    responsive: [                 
                        {
                        breakpoint: 900,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,
                            infinite: true,
                            dots: true,                    
                        }
                },          
                {
                breakpoint: 767,
                    settings: {
                        slidesToShow: 1,
                        slidesToScroll: 1,  
                        centerPadding:'0px',
                        centerMode: true,
                        arrows:false,
                        autoplay:true
                    }
                }]
            },
      }  
    },
    components:{
        NuxtSSRScreenSize,
        videoPlayer
    },
    watch:{
      '$vssWidth': function(newVal,oldVal){
        this.screenWidth = newVal
      }
    },
    filters:{
        truncate(value,length){
            length = length || 15;
            if (!value || typeof value !== "string") return "";
            if (value.length <= length) return value;
            return value.substring(0, length) + "...";
        }
    },
       created(){
        this.screenWidth = this.$vssWidth        
    },
}
</script>

<style lang="scss">

</style>