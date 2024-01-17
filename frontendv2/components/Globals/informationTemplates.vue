<template>
    <div>
        <div v-if="loading">
            <loading-template template="templatesInformation"></loading-template>
        </div>
        <template v-else>            
             <div class="col-12 col-sm-12 text-template" :class="info.related_content || info.template == '8' ? 'pt-lg-5 mt-lg-3':''" v-for="info in information" :key="info.id" v-if="info.seo_url == $route.params.slug">                                                          
                  <h2 :class="info.template == '8' || info.related_content == true ? 'd-none':''" class="title-template">{{info.title}}</h2>                                              
                    <template v-if="info.template == '1'">                      
                            <p v-if="info.text_content_first[0]" v-for="text in info.text_content_first" :key="text.id" v-html="text.text"></p>       
                            <div v-if="info.text_image_first" v-for="image in info.text_image_first" :key="image.id">                                                
                                <div class="row mt-5 mb-5">
                                    
                                    <div class="col-12 col-lg-6">
                                        <p v-html="image.text"></p>                              
                                    </div>
                                    <div class="col-12 col-lg-6">
                                        <div v-if="image.type == 'IMAGE'">
                                            <img :src="image.image_desktop" class="img-fluid w-100  right-img" alt="">                                                                             
                                        </div>
                                        <div v-else>
                                            <iframe class="right-video" width="600" height="300"
                                                :src="image.url">
                                            </iframe>
                                        </div>
                                    </div>
                                </div>
                            </div>
                    </template>
                    <template v-else-if="info.template == '2'">                      
                            <p v-if="info.text_content_first[0]" v-for="text in info.text_content_first" :key="text.id" v-html="text.text"></p>    
                            <div v-if="info.gallery_content_first" v-for="image in info.gallery_content_first.slice(0,1)" :key="image.id">
                                <div v-if="image.type == 'IMAGE'">
                                    <img :src="image.image_desktop" class="img-fluid w-100 big-img" alt="">                                                                     
                                </div>
                                <div v-else>
                                    <iframe class="big-video" width="100%" height="550"
                                    :src="image.url">
                                    </iframe>
                                </div> 
                            </div>
                            <p v-for="text in info.text_content_second" :key="text.id" v-html="text.text"></p>    
                    </template>
                    <template v-else-if="info.template == '3'">                      
                        <p v-if="info.text_content_first[0]" v-html="info.text_content_first[0].text"></p>    
                        <div v-if="info.gallery_content_first" v-for="image in info.gallery_content_first.slice(0,1)" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">                                
                                <div class="big-video first-image" :style="`background-image:url('${image.image_desktop}')`"></div>                                                                 
                            </div>
                             <div v-else>
                                 <iframe class="big-video" width="100%" height="550"
                                    :src="image.url">
                                </iframe>
                            </div>
                        </div>                                   
                        <p v-if="info.text_content_second" v-for="text in info.text_content_second" :key="text.id" v-html="text.text"></p>    
                    </template>
                    <template v-else-if="info.template == '4'">                      
                        <p v-if="info.text_content_first[0]" v-for="text in info.text_content_first" :key="text.id" v-html="text.text"></p>    
                        <div v-if="info.gallery_content_first" v-for="image in info.gallery_content_first.slice(0,1)" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">                                                            
                                <div class="big-video first-image" :style="`background-image:url('${image.image_desktop}')`"></div>                                                                 
                            </div>
                             <div v-else>
                                 <iframe class="big-video" width="100%" height="450"
                                    :src="image.url">
                                </iframe>
                            </div>
                        </div>                                         
                        <p v-for="text in info.text_content_second" :key="text.id" v-html="text.text"></p>  
                        <div v-for="image in info.gallery_content_second" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">                                
                                <div class="big-video other-image" :style="`background-image:url('${image.image_desktop}')`"></div>
                            </div>
                             <div v-else>
                                 <iframe class="big-video" width="100%" height="450"
                                    :src="image.url">
                                </iframe>
                            </div>
                        </div>
                        <div class="row">
                            <div class="col-12 col-lg-6" v-for="text in info.text_content_third" :key="text.id">
                                <p v-html="text.text"></p>                          
                            </div>
                            <div class="col-12">
                                <p v-for="text in info.text_content_fourth" v-if="info.text_content_fourth" :key="text.id" v-html="text.text"></p>  
                            </div>
                        </div>
                    </template>
                    <template v-else-if="info.template == '5'">                        
                        <p  v-for="text in info.text_content_first" :key="text.id" v-html="text.text"></p>    
                        <div v-for="image in info.gallery_content_first.slice(0,1)" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">                                
                                <div class="big-video principal_img" :style="`background-image:url('${image.image_desktop}')`"></div>
                            </div>
                            <div v-else>
                                 <iframe class="big-video" width="100%" height="550"
                                    :src="info.gallery_content_first[0].url">
                                </iframe>
                            </div>
                        </div> 
                        <div v-if="info.text_image_first" v-for="image in info.text_image_first" :key="image.id">                                                
                            <div class="row mt-2 mt-xl-4 mb-2 mb-xl-4">
                                
                                <div class="col-12 col-lg-6">
                                    <p v-html="image.text"></p>                              
                                </div>
                                <div class="col-12 col-lg-6">
                                    <div v-if="image.type == 'IMAGE'">                                        
                                        <div class="big-video two_column_img column_right" :style="`background-image:url('${image.image_desktop}')`"></div>                                        
                                    </div>
                                    <div v-else>
                                        <iframe class="right-video" width="100%" height="300"
                                            :src="image.url">
                                        </iframe>
                                    </div>
                                </div>
                            </div>
                        </div>   
                        <p v-for="text in info.text_content_second" :key="text.id" v-html="text.text"></p>   
                        <div v-for="image in info.image_text_content" v-if="info.image_text_content" :key="image.id">                                                
                            <div class="row mt-2 mt-xl-4 mb-2 mb-xl-4">                                                               
                                <div class="col-12 col-lg-6">
                                    <div v-if="image.type == 'IMAGE'">                                        
                                        <div class="big-video two_column_img column_left" :style="`background-image:url('${image.image_desktop}')`"></div>                                        
                                    </div>
                                    <div v-else>
                                        <iframe class="left-video" width="100%" height="300"
                                        :src="image.url">
                                        </iframe>
                                    </div>
                                </div>
                                <div class="col-12 col-lg-6">
                                    <p v-html="image.text"></p>                              
                                </div>
                            </div>
                        </div>  
                        <div v-for="image in info.text_image_second" v-if="info.text_image_second" :key="image.id">                                                
                            <div class="row mt-2 mt-xl-4 mb-2 mb-xl-4">                                
                                <div class="col-12 col-lg-6">
                                    <p v-html="image.text"></p>                              
                                </div>
                                <div class="col-12 col-lg-6">
                                    <div v-if="image.type == 'IMAGE'">                                        
                                        <div class="big-video two_column_img column_right" :style="`background-image:url('${image.image_desktop}')`"></div>
                                    </div>
                                    <div v-else>
                                        <iframe class="right-video" width="100%" height="300"
                                    :src="image.url">
                                </iframe>
                                    </div>
                                </div>
                            </div>
                        </div>      
                        <p v-for="text in info.text_content_third" :key="text.id" v-html="text.text"></p> 
                        <div v-for="image in info.gallery_content_third" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">                                
                                <div class="big-video other-image" :style="`background-image:url('${image.image_desktop}')`"></div>
                            </div>
                            <div v-else>
                                <iframe class="big-video" width="100%" height="550"
                                    :src="image.url">
                                </iframe>
                            </div> 
                        </div>  
                        <p v-for="text in info.text_content_fourth" :key="text.id" v-html="text.text"></p>                             
                    </template>
                    <template v-else-if="info.template == '6'">                                             
                        <div v-for="image in info.gallery_content_first.slice(0,1)" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">                                
                                <div class="principal_img" :style="`background-image:url('${image.image_desktop}')`"></div>
                            </div>
                            <div v-else>
                                <iframe class="big-video big-video-first" width="100%" height="550"
                                    :src="image.url">
                                </iframe>
                            </div> 
                        </div>                   
                        <p v-for="text in info.text_content_second" :key="text.id" v-html="text.text"></p>              
                        <div v-for="image in info.gallery_content_second" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">                                
                                <div class="middle_img" :style="`background-image:url('${image.image_desktop}')`"></div>
                            </div>
                            <div v-else>
                                <iframe class="big-video" width="100%" height="550"
                                    :src="image.url">
                                </iframe>
                            </div> 
                        </div>                                                                                                                                                   
                        <p v-for="text in info.text_content_third" :key="text.id" v-html="text.text"></p>
                        <div v-for="image in info.gallery_content_third" v-if="info.gallery_content_third" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">
                                <div class="middle_img" :style="`background-image:url('${image.image_desktop}')`"></div>
                            </div>
                            <div v-else>
                                <iframe class="big-video" width="100%" height="550"
                                    :src="image.url">
                                </iframe>
                            </div> 
                        </div>   
                        <p class="mt-2 mb-3" v-for="text in info.text_content_fourth"  :key="text.id" v-html="text.text"></p>                          
                        <p class="mt-3 mb-2 t-blue text-center" v-if="info.title_text_content_fourth" v-for="text in info.title_text_content_fourth" :key="text.id" v-html="text.text"></p>
                        <div v-for="image in info.gallery_content_fourth" v-if="info.gallery_content_fourth" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">
                                <div class="middle_img" :style="`background-image:url('${image.image_desktop}')`"></div>
                            </div>
                            <div v-else>
                                <iframe class="big-video" width="100%" height="550"
                                    :src="image.url">
                                </iframe>
                            </div> 
                        </div>                             
                        <p class="mt-3 mb-3" v-for="text in info.text_content_fifth" :key="text.id" v-html="text.text"></p>         
                        <div class="row mt-3 mb-3" v-if="info.gallery_content_fifth">
                            <div class="col-12 col-lg-6" v-if="info.gallery_content_fifth[0]">
                                <h5 class="t-blue pl-3 pr-3 text-center title-gallery" v-html="info.gallery_content_fifth[0].title"></h5>
                                <div v-if="info.gallery_content_fifth[0].type == 'IMAGE'">                                                                        
                                    <div class="two_column_img" :style="`background-image:url('${info.gallery_content_fifth[0].image_desktop}')`"></div>                                                                   
                                </div>
                                <div v-else>
                                    <iframe class="big-video two_column_img" width="100%" height="550"
                                        :src="info.gallery_content_fifth[0].url">
                                    </iframe>
                                </div> 
                                <p v-if="info.text_content_sixth[0]" v-html="info.text_content_sixth[0].text"></p>
                            </div>
                            
                            <div class="col-12 col-lg-6" v-if="info.gallery_content_fifth[1]">
                                <h5 class="t-blue pl-3 pr-3 text-center title-gallery" v-html="info.gallery_content_fifth[1].title"></h5>
                                <div v-if="info.gallery_content_fifth[1].type == 'IMAGE'">                                                                        
                                    <div class="two_column_img " :style="`background-image:url('${info.gallery_content_fifth[1].image_desktop}')`"></div>                                                                   
                                </div>
                                <div v-else>
                                    <iframe class="big-video two_column_img" width="100%" height="550"
                                        :src="info.gallery_content_fifth[1].url">
                                    </iframe>
                                </div> 
                                <p v-if="info.text_content_sixth[1]" v-html="info.text_content_sixth[1].text"></p>
                            </div>                            
                        </div>                                                
                        <p v-for="text in info.text_content_seventh" :key="text.id" v-html="text.text"></p>                                                                             
                    </template>
                    <template v-else-if="info.template == '8'">
                        <p v-if="info.text_content_first" v-for="text in info.text_content_first" :key="text.id" v-html="text.text"></p>    
                        <div v-if="info.gallery_content_first" >
                            <div class="slider-internal" v-if="info.gallery_content_first[0].type == 'IMAGE'">                                
                                <VueSlickCarousel class="" v-bind="slickOptions">                            
                                    <div class="p-1 p-t-md-3 pb-md-3" v-for="image in info.gallery_content_first" :key="image.id">                                        
                                        <div class="image-slide big-video" :style="`background-image:url('${image.image_desktop}')`">

                                        </div>
                                    </div>
                                </VueSlickCarousel> 
                            </div>
                            <div v-else>
                                 <iframe class="big-video" width="100%" height="450"
                                    :src="info.gallery_content_first[0].url">
                                </iframe>
                            </div>                            
                        </div> 
                        <p v-for="text in info.text_content_second"  :key="text.id" v-html="text.text"></p>               
                        <div v-for="image in info.gallery_content_second" :key="image.id">
                            <div v-if="image.type == 'IMAGE'">
                                <div class="big-video other-image" :style="`background-image:url('${image.image_desktop}')`"></div>
                            </div>
                            <div v-else>
                                <iframe class="big-video" width="100%" height="450"
                                    :src="image.url">
                                </iframe>
                            </div> 
                        </div> 
                        <p v-for="text in info.text_content_third" :key="text.id" v-html="text.text"></p>               
                    </template>
                    <template v-else>
                        <h4 class="text-center pt-5">No hay informacion</h4>
                    </template>
            </div>
        </template>
    </div>
</template>

<script>
import loadingTemplate from '@/components/Loading'
export default {
    data(){
        return{
            loading:false,
            slickOptions: {
                dots: true,        
                infinite: true,        
                adaptiveHeight:true,        
                speed: 500,        
                slidesToShow: 1,
                slidesToScroll: 1,  
                cssEase: 'linear', 
                arrows:false,
            },
        }
    },
    components:{
        loadingTemplate
    },
    props:{
        information:Array
    },
    created(){
        this.loading = true;
    },
    mounted(){
        setTimeout(() => {
            this.loading = false;
        }, 500);
    },    
}
</script>

<style lang="scss">
.two-columns{
    column-count:2;
    @media screen and (max-width:500px){
        column-count: 1;
    }
}
.title-gallery{
    margin-top:15px;
    margin-bottom:-15px;
    @media screen and (max-width:500px){
        font-size:1.5rem!important;
    }
}
.slider-internal{
    @media screen and (max-width:360px){
        position:relative;
        left:-6px;
    }
    .image-slide{
        width:100%;
        height:450px;
        border-radius: 50px 10px 50px 10px;
        overflow: hidden;
        background-position: center;
        background-size:cover;
        background-repeat: no-repeat;
        display:block;
        @media screen and (max-width:500px){
            height:200px;
        }
    }
    .slick-dots{
        bottom:0px;
        margin:auto;
        @media screen and (max-width:500px){
            position:relative;
        }
    }
}
</style>