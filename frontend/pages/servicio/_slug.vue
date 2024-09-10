<template>
  <div class="pt-5">
     <client-only>
        <div class="template-info service-template">
            <div class="breadcrump-base">
            <b-breadcrumb class="mt-sm-4 container">
                <b-breadcrumb-item to="/">
                <b-icon icon="house-door" scale="1.25" shift-v="1.25" aria-hidden="true"></b-icon>
                </b-breadcrumb-item>
                <b-breadcrumb-item to="/servicios">Servicios</b-breadcrumb-item>
                <b-breadcrumb-item active>{{ this.service && this.service.seo_title ? this.service.seo_title : 'Default Title' }}</b-breadcrumb-item>
            </b-breadcrumb>
        </div>
        <whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>

      <div class="container-fluid pt-4">
          <div class="row text-template pt-1 service-template-text">
                <div class="container">
                  <h2 class="text-center mx-auto title-services pt-0 pb-3">{{service.title}}</h2>
                </div>
                <template v-if="service.template == '1'">
                        <div class="container">
                            <p v-for="text in service.text_content_first" :key="text.id" v-html="text.text"></p>
                        </div>
                        <div class="container pl-lg-4 pr-lg-4" v-for="image in service.text_image_first" :key="image.id">
                            <div class="row mt-sm-4 two-columns-services" :class="service.file ? 'mb-3':'mb-5'">

                                <div class="col-12 col-lg-6 col-text one-column">
                                    <div class="container pl-lg-4 pt-2">
                                        <p class="title-service  t-blue t-barlow-bold">{{image.title}}</p>
                                        <p v-html="image.text"></p>
                                      <div v-for="bt in service.button">
                                        <button style="width: 125px; margin-left: 10px !important; background-color: #081c84;"
                                                @click="navigateToPage(bt.url)" v-if="bt.type === 'BLUE'" type="button"
                                                class="btn btn-global btn-pink mx-auto d-flex justify-content-center mt-5 mb-2 btn-primary">
                                          {{ bt.name }}
                                        </button>
                                        <button style="width: 125px; margin-left: 10px !important;"
                                                @click="navigateToPage(bt.url)" v-if="bt.type === 'MAGENTA'" type="button"
                                                class="btn btn-global btn-pink mx-auto d-flex justify-content-center mt-5 mb-2 btn-primary">
                                          {{ bt.name }}
                                        </button>
                                      </div>
                                    </div>
                                </div>
                                <div class="col-12 col-lg-6 col-with-img pr-lg-5">
                                    <div v-if="image.type == 'IMAGE'">
                                        <div class="img-service" :style="`background-image:url('${image.image_desktop}')`"></div>
                                    </div>
                                    <div v-else>
                                        <b-embed
                                        class="iframe-video"
                                            type="iframe"
                                            aspect="16by9"
                                            :src="image.url"
                                            allowfullscreen
                                        ></b-embed>
                                    </div>
                                </div>
                            </div>
                        </div>
                </template>
                <template v-else-if="service.template == '2'">
                        <div class="container">
                            <p v-for="text in service.text_content_first" :key="text.id" v-html="text.text"></p>

                            <div  v-for="image in service.gallery_content_first" :key="image.id">
                                <div v-if="image.type == 'IMAGE'">
                                    <!-- <img :src="image.image_desktop" class="img-border img-fluid w-100" alt="">  -->
                                    <div class="img-service-big" :style="`background-image:url('${image.image_desktop}')`"></div>
                                </div>
                                <div v-else>
                                    <b-embed
                                    class="iframe-video"
                                        type="iframe"
                                        aspect="16by9"
                                        :src="image.url"
                                        allowfullscreen
                                    ></b-embed>
                                </div>
                                <div v-for="bt in service.button">
                                  <button style="width: 125px; margin-left: 10px !important; background-color: #081c84;"
                                          @click="navigateToPage(bt.url)" v-if="bt.type === 'BLUE'" type="button"
                                          class="btn btn-global btn-pink mx-auto d-flex justify-content-center mt-5 mb-2 btn-primary">
                                    {{ bt.name }}
                                  </button>
                                  <button style="width: 125px; margin-left: 10px !important;"
                                          @click="navigateToPage(bt.url)" v-if="bt.type === 'MAGENTA'" type="button"
                                          class="btn btn-global btn-pink mx-auto d-flex justify-content-center mt-5 mb-2 btn-primary">
                                    {{ bt.name }}
                                  </button>
                                </div>
                            </div>
                            <p class="t-blue t-barlow"  v-html="service.text_content_second[0].text"></p>

                            <div class="container pt-2 pt-sm-4">
                                <div class="row pl-3 pr-3">
                                    <div class="col-12 col-lg-6">
                                        <p class="title-service t-blue t-barlow-bold" v-html="service.text_content_second[1].title"></p>
                                        <p class="t-blue t-barlow"  v-html="service.text_content_second[1].text"></p>
                                    </div>
                                    <div class="col-12 col-lg-6">
                                        <p class="title-service t-blue t-barlow-bold"  v-html="service.text_content_second[2].title"></p>
                                        <p class="t-blue t-barlow"  v-html="service.text_content_second[2].text"></p>
                                    </div>
                                </div>
                            </div>
                        </div>


                </template>
              <div v-if="service.file" class="container mx-auto text-center mt-4 mb-5 mb-sm-0 mb-md-3 mt-sm-3 mt-lg-4 mb-lg-5">
                  <a @click.prevent="downloadImage(service.file,service.seo_url+'.pdf')" class="mx-auto btn btn-global btn-pink" >Descargar Brochure <b-icon class="ml-2" icon="download" aria-hidden="true"></b-icon></a>
              </div>
          </div>
      </div>
      </div>
      <contact-form  :serviceType="service.type" :serviceId="service.id" :isService="true" class="service-contact" originData="CONTACT" titleContact="¿Deseas recibir más información?"></contact-form>
     </client-only>
  </div>
</template>

<script>
import socialfloat from '@/components/Globals/social-float'
import informationTemplates from '@/components/Globals/informationTemplates'
import contactForm from '@/components/Globals/ContactForm'
import Whatsapp from '~/components/Globals/whatsapp.vue'
import { saveAs } from 'file-saver';
var FileSaver = require('file-saver');
export default {
      head() {
        if(this.service){
            return {
            title: this.service.title,
            meta: [
                { charset: 'utf-8' },
                { name: 'viewport', content: 'width=device-width, initial-scale=1' },
                {
                    hid: 'keywords',
                    name: 'keywords',
                    content: this.service.seo_keyword
                },
                {
                hid: 'description',
                name: 'description',
                content: this.service.seo_description
                },
                { hid: 'og:type',
                name: 'og:type',
                content: 'blog'
                },
                { hid: 'og:url',
                name: 'og:url',
                content: this.baseUrl+'/servicio/'+this.service.seo_url
                },
                { hid: 'og:title',
                name: 'og:title',
                content: this.service.title
                },
                { hid: 'og:description',
                name: 'og:description',
                content: this.service.seo_description
                },
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image',
                name: 'og:image',
                property:'og:image',
                content: this.service.seo_image
                },
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image',
                name: 'og:image',
                content: this.service.seo_image
                },
                { hid: 'og:image',
                name: 'og:image',
                content: this.service.seo_image
                },
                { hid: 'og:image',
                prefix: 'og:http://ogp.me/ns#',
                property:'og:image',
                content: this.service.seo_image
                },
                { hid: 'og:image',
                name: 'og:image',
                content: this.service.seo_image
                },
                { hid: 'og:image',
                name: 'og:image',
                content: this.service.seo_image
                },
                {
                hid: 'og:image:secure_url',
                property: 'og:image:secure_url',
                content: this.service.seo_image
                },
                {
                hid: 'og:image:alt',
                property: 'og:image:alt',
                content: 'Asociación de Bancos del Perú'
                },
                {
                hid: 'twitter:title',
                name: 'twitter:title',
                content: this.service.title
                },
                {
                hid: 'twitter:description',
                name: 'twitter:description',
                content: this.service.seo_description
                },
                {
                hid: 'twitter:image',
                name: 'twitter:image',
                content: this.service.seo_image
                },
                {
                hid: 'twitter:image:alt',
                name: 'twitter:image:alt',
                content: 'Servicio de Asociación de Bancos del Perú'
                }
            ],
            }
        }
    },
    components:{
        socialfloat,
        informationTemplates,
        contactForm,
		Whatsapp
    },
    async asyncData({ $axios, route }) {
        const services = await $axios.$get(`/service/?seo_url=${route.params.slug}`)
        const service = services[0];
        const baseUrl = process.env.baseUrl;
        const otherPages = await $axios.$get(`/other-pages/`)   
        return { service, baseUrl, otherPages }
    },
    methods:{
        navigateToPage(page) {
          window.location.href = page;
        },
        downloadImage(file,name){
            FileSaver.saveAs(file, name);
        },
        forceFileDownload(response, title) {
            const url = window.URL.createObjectURL(new Blob([response.data]))
            const link = document.createElement('a')
            link.href = url
            link.setAttribute('download', title)
            document.body.appendChild(link)
            link.click()
        },
        downloadWithAxios(url, title) {
            this.$axios({
                method: 'get',
                url,
                responseType: 'arraybuffer',
            })
                .then((response) => {
                this.forceFileDownload(response, title)
                })
                .catch((e) => console.log('error occured ' + e))
        },
    }
}
</script>

<style lang="scss" scoped>
.big-image{
    height: 325px;
    position: relative;
    left: 65px;
    @media screen and (max-width:1024px){
        width:100%;
        height:auto;
    }

}
.title-services{
    @media screen and (min-width:1024px){
        max-width:910px;
    }
}
.title-services{
    .text-template{
        img{
            border-radius: 25px 0px 0px;
        }
        h2{
            @media screen and (max-width:1024px){
                font-size: 2rem;
            }
        }
    }
}

@media screen and (min-width:767px) and (max-width:769px){
    .service-template{
        margin-top:-30px;
    }
    .service-template-text{
        width: 100%;
        display: block;
        margin: 0 auto;
        padding: 15px;
    }
    .col-with-img{
        margin-top:20px;
    }
}

.service-template{
    @media screen and (max-width:500px){
        .text-template{
            .container{
                padding:0;

            }
        }
    }
    @media screen and (min-width:1023px) and (max-width:1225px){
        .text-template{
            padding-left:30px;
        }
    }
}

.one-column{
    .title-service{
        font-size: 1.5rem;
        color:#001D85;
        @media screen and (min-width:500px) and (max-width:900px) and (orientation: landscape){
            text-align: center;
        }
        @media screen and (max-width:500px){
            text-align: center;
        }
    }
    @media screen and (max-width:760px){
    .container{
        p{
            ul{
                padding-left:20px;
            }
           span{
               strong{
               font-family: "Barlow-bold";
           }
           }
        }
    }
    }
}

.two-columns-services{
    @media screen and (min-width:767px) and (max-width:769px){
        flex-direction: column-reverse;
    }
    .col-text{
        p{
            span{
                strong,b{
                    font-family: "Barlow-bold";
                }
            }
        }
        @media screen and (min-width:1100px){
            padding-left:60px;
        }
    }
    .col-with-img{
        .img-service{
            padding-right:0;
            border-radius: 40px 10px 40px 10px;
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            height: 348px;
        }
    }
    @media screen and (min-width:1024px) and (max-width:1367px){
        max-width: 1364px;
        margin:auto;
        img{
            padding-right:0;
            border-radius: 30px 10px 30px 10px;
        }
        .col-with-img{
            padding-right:0;
            margin-right: 0;
            .img-service{
                padding-right:0;
                border-radius: 30px 10px 30px 10px;
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
                height: 348px;
            }
        }
    }
    @media screen and (min-width:900px){
        .col-text{
            min-width:400px;
            padding-left:0px;
        }
        .col-with-img{
            min-width:400px;
        }
    }
    @media screen and (min-width:1260px){
        .col-text{
            min-width:500px;
        }
        .col-with-img{
            min-width:500px;
            padding-right: 50px!important;
        }
    }

    @media screen and (max-width:760px){
        .col-text{
            order:2;
        }
        .col-with-img{
            order:1;
            margin:15px auto;
              .img-service{
                height: 234px;
                margin-bottom:10px;
            }
        }
    }
    .btn-global{
        @media screen and (min-width:550px) and (max-width:900px) and (orientation:landscape){
            margin-bottom: 0px!important;
        }
    }
}

.img-service-big{
    width:100%;
    height:450px;
    border-radius: 40px 10px 40px 10px;
    background-size:cover;
    background-repeat: no-repeat;
    background-position: center;
    @media screen and (max-width:760px){
        border-radius: 30px 10px 30px 10px;
        height:200px;
    }
}
.two-column-p{
    margin-top:15px;
    @media screen and (min-width:768px){
         column-count: 2;
    }
    @media screen and (max-width:600px){

        p{
            span{
                text-align: center;
            }
        }
    }
}
.iframe-video{
    width:100%;
    height: 275px;
    border-radius: 40px 10px 10px 10px;
    @media screen and (min-width:1022px) and (max-width:1025px) and (orientation:landscape){
        height:213px;
    }
    @media screen and (min-width:550px) and (max-width:900px) and (orientation:landscape){
        height:290px;
        border-radius: 40px 10px 10px 10px;
    }
    @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
        height:340px;
    }
     @media screen and (max-width:600px){
         height:190px;
         border-radius: 30px 10px 10px 10px;
         overflow: hidden;
         border-radius: 10px;
     }
}

.img-border{
    border-radius: 40px 10px 40px 10px;
    margin:15px 0;
    @media screen and (max-width:600px){
        border-radius: 30px 10px 30px 10px;
        margin:10px auto;
    }
}
.title-service{
    font-size: 1.5rem;
    color:#001D85;
    @media screen and (max-width:500px){
        text-align: center;
    }
}


ul{
    padding-left:20px!important;
}

</style>
