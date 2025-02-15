<template>
  <div class="banner-asbanc" v-if="!loading">
        <b-carousel
            id="carousel-fade"            
            fade
            indicators
            v-if="slides"
        >
            <b-carousel-slide
                v-for="banner in slides"
                :key="`desktop-${banner.id}`"
                class="desktop-slide"
                v-if="!isMobile"
                :style="`background-image: url('${banner.image_desktop}')`"
            >
                <div class="text-banner">
                    <a 
                        :href="banner.url" 
                        class="btn btn-global mb-4"
                        :style="{ 
                                    color: banner.color_text_button, 
                                    backgroundColor: banner.color_button 
                                }"
                    >
                        {{ banner.text_button }}
                    </a>
                </div>
            </b-carousel-slide>

            <b-carousel-slide
                v-for="banner in slides"
                :key="`mobile-${banner.id}`"
                class="mobile-slide"
                v-if="isMobile"
                :style="`background-image: url('${banner.image_mobile}')`"
            >
                <div class="text-banner">
                    <a 
                        :href="banner.url" 
                        class="btn btn-global mb-4"
                        :style="{ 
                                    color: banner.color_text_button, 
                                    backgroundColor: banner.color_button 
                                }"
                    >
                        {{ banner.text_button }}
                    </a>
                </div>
            </b-carousel-slide>
            
        </b-carousel>
  </div>
</template>

<script>
export default {  
    props:{
        slides:Array
    },        
    data(){
        return{
            loading: true,
            screenWidth: window.innerWidth // Initial screen width
        }
    },
    created () {
        this.$nextTick(function () {
           this.loading = false
       });
       // Listen for window resize events to update screen width
       window.addEventListener("resize", this.updateScreenWidth);
    },
    beforeDestroy() {
        // Clean up the event listener to avoid memory leaks
        window.removeEventListener("resize", this.updateScreenWidth);
    },
    computed: {
        isMobile() {
        return this.screenWidth <= 1024; // Define the breakpoint for mobile
        }
    },
    methods:{
        overlayColor(color,size){
            if(color == 'BLUE'){
                if(size == 'desktop'){
                    return 'azul-overlay.png'
                }else{
                    return 'azul-overlay-mobile.png'
                }
            }else if(color == 'YELLOW'){
                if(size == 'desktop'){
                    return 'amarillo-overlay.png'
                }else{
                    return 'amarillo-overlay-mobile.png'
                }
            }else if(color == 'MAGENTA'){
                if(size == 'desktop'){
                    return 'rosa-overlay.png'
                }else{
                    return 'rosa-overlay-mobile.png'
                }
            }else{
                if(size == 'desktop'){
                    return 'celeste-overlay.png'
                }else{
                    return 'celeste-overlay-mobile.png'
                }
            }
        },
        updateScreenWidth() {
            this.screenWidth = window.innerWidth;
        }
    },
    watch:{
      '$vssWidth': function(newVal,oldVal){
        this.screenWidth = newVal
      }
  },
}
</script>

<style lang="scss">
    .banner-asbanc{
        overflow: hidden;
        border-radius: 0px 0px 85px 85px;
        @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
            margin-top: -15px;
        }
        @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
            margin-top:-15px;
        }
        @media screen and (max-width:600px) {
            margin-bottom:0px;
            margin-top: -10px;
            .carousel{
                height:480px;   
             
            }
        }        
        .carousel{
                @media screen and (min-width:500px) and (max-width:900px) {
                    height:380px;                       
                }
        }
        .carousel-inner{      
            @media screen and (min-width:500px) and (max-width:900px) {
                border-radius: 0px 0px 50px 50px;     
            }
            @media screen and (max-width:600px) {
                border-radius: 0px 0px 15px 15px;                
            }      
            .carousel-item{
                height:580px;
                background-size:cover;
                background-position: center center;
                background-repeat: no-repeat;
                position: relative;
                @media screen and (min-width:500px) and (max-width:900px) {
                    height:350px;   
                }
                @media screen and (min-width:500px) and (max-width:900px) and (orientation: landscape) {
                    height:310px;   
                }
                @media screen and (max-width:500px) {
                    height:400px;
                }
                img{
                    @media screen and (max-width:993px) {
                       &.img-fluid.w-100.d-block{
                           display: none!important;
                       }
                    }
                }
                .carousel-caption{
                    position:initial;
                    .overlay-banner{
                        position: absolute;             
                        width: 100%; 
                        height: 100%; 
                        top: 0;
                        left: 0;                                 
                        z-index: 2; 
                        background-repeat: no-repeat;
                        background-position-x: 0%;      
                        @media screen and (min-width:500px) and (max-width:900px) {
                            background-size: 86%;
                        }         
                        @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
                            background-size: 92%;
                        }
                        @media screen and (min-width:500px) {
                            &.desktop{
                                display: flex;
                            }
                            &.mobile{
                                display: none;
                            }
                        }
                        @media screen and (max-width:500px) {
                            bottom:0;
                            background-size: 93%;
                            left: 0px;
                            opacity: 0.9;                            
                            &.desktop{
                                display: none;
                            }
                            &.mobile{
                                display: flex;
                            }
                        }
                        @media screen and (max-width:321px) {
                            background-size: 100%!important;
                        }
                    }   
                    .text-banner{
                        position:absolute;
                        top: 90%;
                        transform: translateY(-50%);
                        left:35%;
                        z-index: 10;
                        text-align: center;
                        @media screen and (max-width:1024px) {
                            left:15%;
                        }
                        @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
                            margin-right:25%;
                            top:56%;
                        }
                        h1{
                            color:white;
                            max-width: 350px;
                            text-align: center;                            
                        }
                        h3{
                            @media screen and (min-width:1022px) and (max-width:1025px) and (orientation:landscape){
                                min-width:400px;
                            }
                            @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
                                font-size: 1.75rem;
                                padding-top:35px;
                            }
                        }
                    }
                }
                @media screen and (max-width:600px) {
                    .carousel-caption{
                        bottom:50px;
                        h3{
                            font-size:1.4rem;
                        }
                    }
                }
            }
        }
    }
    .banner_home{
        .carousel-indicators{
            @media screen and (min-width:1024px) {
                margin-bottom:66px;
            }
            @media screen and (min-width:500px) and (max-width:900px) {
                justify-content: center;
                bottom:-15px;
            }
            @media screen and (max-width:600px) {
                justify-content: center;
                margin-left:15%;                
            }
        }
    }

    .desktop-slide {
        display: block;
    }

    .mobile-slide {
        display: none;
    }

    @media screen and (max-width: 1024px) {
        .desktop-slide {
            display: none;
        }

        .mobile-slide {
            display: block;
        }
    }
</style>