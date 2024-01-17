<template>
  <div class="webinar-intern">
    <div class="mt-1 mt-md-0 breadcrump-base breadcrump-webinar">
        <b-breadcrumb class="mt-sm-4 container mb-0">
            <b-breadcrumb-item to="/">
            <b-icon icon="house-door" scale="1.25" shift-v="1.25" aria-hidden="true"></b-icon>            
            </b-breadcrumb-item>
            <b-breadcrumb-item to="/eventos#webinars">Webinars</b-breadcrumb-item>                        
            <b-breadcrumb-item active>{{ webinar.seo_title}}</b-breadcrumb-item>
        </b-breadcrumb>        
        <social-float :url="baseUrl+'/webinar/'+webinar.seo_url"  :hashtags="webinar.seo_keyword" :titulo="webinar.title" class="mt-3 mb-2 mt-sm-5 webinars-socials"></social-float>
      </div>                  
      <div class="container mb-3 mb-sm-2 mb-xl-5">
           <b-carousel                                    
            class="principal-banner webinar-banner"
        >            
            <b-carousel-slide
            v-for="banner in webinar.webinar_banner"
            :key="banner.id"                     
            :style="`background-image:url('${banner.image}');`"
            >                   
            <!-- <div class="overlay-banner" :style="`background: linear-gradient(95deg, ${banner.color} 0%, ${banner.color} 40%, rgba(146,207,254,0) 60%);`"></div> -->
            <div class="overlay-banner desktop" :style="`background-image:url(/images/${overlayColor(banner.color,'desktop')})`"></div>
            <div class="overlay-banner mobile" :style="`background-image:url(/images/${overlayColor(banner.color,'mobile')})`"></div>
                <div class="text-banner">
                    <h1>{{webinar.title}}</h1>                
                </div>
            </b-carousel-slide>         
         
        </b-carousel>
      </div>
        <div class="dropdown-zone mb-5" >      
            <b-dropdown id="dropdown-asosiacion" :text="tabInfo[tabSelected].title" class="d-block d-lg-none mx-auto with-line no-line-mobile">
                <b-dropdown-item v-for="tab in tabInfo" :key="tab.id" @click="tabSelected = tab.id">{{tab.title}}</b-dropdown-item>              
            </b-dropdown>
        </div>
        
        <client-only>
                <b-tabs content-class="mb-5 pt-sm-5 tab-global webinar-tabs" v-model="tabSelected" justified>
                <b-tab title="Detalle" active>
                    <h2 class="text-center title t-blue p-3 mt-0 mb-2 d-block d-sm-none"><span v-if="webinar.webinar_sponsors.length > 1">Patrocinadores</span> <span v-else>Patrocinador</span></h2>
                    <div v-for="detail in webinar.webinar_detail" :key="detail.id">
                        <div class="information-detail container pl-sm-5 d-flex justify-content-sm-start flex-sm-row flex-column">
                            <p class="pl-sm-3 detail-p"><img class="pb-1 pl-sm-3" src="/images/calendar.png" alt=""> <span class="pl-2 t-gray-2 font-weight-bold">{{$moment(detail.register_date).format('DD/MM/YYYY')}}</span> </p>
                            <p class="pl-sm-3 detail-p"><img class="pb-1 pl-sm-3" src="/images/clock.png" alt=""> <span class="pl-2 t-gray-2 font-weight-bold">{{detail.schedule}}</span> </p>
                            <p class="pl-sm-3 detail-p"><img class="pb-1 pl-sm-3" src="/images/work.png" alt=""> <span class="pl-2 t-gray-2 font-weight-bold">Plataforma: {{detail.platform}}</span> </p>
                        </div>
                         <div class="container mb-3 mb-sm-4" v-if="webinar.webinar_sponsors.length > 1 && webinar.webinar_speakers.length > 1 || webinar.webinar_speakers.length > 1 && webinar.webinar_sponsors.length > 1">                                                
                            <h2 class="text-center title t-blue p-3 d-none d-sm-block"><span v-if="webinar.webinar_sponsors.length > 1">Patrocinadores</span> <span v-else>Patrocinador</span></h2>
                            <div class="d-flex flex-column flex-sm-row justify-content-center">
                                <div class="d-flex flex-column flex-lg-row">
                                    <div class="sponsor-div" target="_blank" v-for="sponsor in webinar.webinar_sponsors" :key="sponsor.id" ><div :href="sponsor.url" class="overlay-sponsor"> <b>{{sponsor.name}}</b> <p>{{ sponsor.description }}</p> <a :href="sponsor.url" target="_blank">Visitar el sitio <b-icon icon="globe" class="mr-3" aria-hidden="true"></b-icon></a></div> <img :src="sponsor.image" class="d-block mx-auto sponsor_img p-3" alt=""></div>
                                </div>
                            </div>
                            <h2 class="text-center t-blue p-3 pt-sm-5">Ponentes</h2>
                            <div class="row d-flex justify-content-center mb-sm-4">
                                <div v-for="speaker in webinar.webinar_speakers" :key="speaker.id" class="ponente text-center pl-3 pr-3">
                                    <img :src="speaker.image" class="img-fluid p-1 pb-2 pb-sm-4 pt-4 p-sm-4" alt="">
                                    <p class="t-blue t-barlow-bold">{{speaker.name}}</p>
                                    <span class="t-blue font-weight-bold">{{ speaker.title }}</span>
                                </div>                           
                            </div>
                            <h2 class="text-center title t-blue p-3 pt-5 pt-sm-3">Descripción</h2>
                            <p class="text-center t-blue pl-sm-5 pr-sm-5 ml-sm-5 mr-sm-5 font-weight-bold" v-for="detail in webinar.webinar_detail" :key="detail.id" v-html="detail.description"></p>                            
                            <h2 class="text-center title t-blue p-3 pt-sm-5" v-if="splitedDirigidos.length != 0">Dirigido</h2>                                                       
                            <div class="dirigido">                          
                                <div v-for="dirigido in splitedDirigidos" :key="dirigido" class="right-line col-sm-2 col-12 text-center t-blue d-block d-md-none">
                                    <span>{{ dirigido }}</span>
                                </div>                          
                                <VueSlickCarousel :centerMode="splitedDirigidos.length < 6 ? true:false" class="pt-4 slick-dirigidos" v-bind="Slickdirigidos" >
                                    <div v-for="dirigido in splitedDirigidos" :key="dirigido" class="slick-box-dirigidos col-sm-2 col-12 text-center t-blue">
                                        <span>{{ dirigido }}</span>
                                    </div>                          
                                </VueSlickCarousel>                                   
                            </div>                
                        </div>   
                        <div class="container mb-3 mb-sm-5" v-if="webinar.webinar_sponsors.length > 1 && webinar.webinar_speakers.length == 1 || webinar.webinar_speakers.length > 1 && webinar.webinar_sponsors.length == 1">                                                
                            <h2 class="text-center title t-blue p-3 d-none d-sm-block"><span v-if="webinar.webinar_sponsors.length > 1">Patrocinadores</span> <span v-else>Patrocinador</span></h2>
                            <div class="d-flex flex-column flex-sm-row justify-content-center">
                                <div class="d-flex flex-column flex-sm-row justify-content-center">
                                    <div class="sponsor-div" target="_blank" v-for="sponsor in webinar.webinar_sponsors" :key="sponsor.id" ><div :href="sponsor.url" class="overlay-sponsor"> <b>{{sponsor.name}}</b> <p>{{ sponsor.description }}</p> <a :href="sponsor.url" target="_blank">Visitar el sitio <b-icon icon="globe" class="mr-3" aria-hidden="true"></b-icon></a></div> <img :src="sponsor.image" class="d-block mx-auto sponsor_img p-3" alt=""></div>
                                </div>
                            </div>
                            <h2 class="text-center t-blue p-3 pt-sm-5"><span v-if="webinar.webinar_speakers.length > 1">Ponentes</span><span v-else>Ponente</span> </h2>
                            <div class="row d-flex justify-content-center mb-sm-4">
                                <div v-for="speaker in webinar.webinar_speakers" :key="speaker.id" class="ponente text-center pl-3 pr-3">
                                    <img :src="speaker.image" class="img-fluid p-1 pb-2 pb-sm-4 pt-4 p-sm-4" alt="">
                                    <p class="t-blue t-barlow-bold">{{speaker.name}}</p>
                                    <span class="t-blue font-weight-bold">{{ speaker.title }}</span>
                                </div>                           
                            </div>
                            <h2 class="text-center title t-blue p-3 pt-5 pt-sm-3">Descripción</h2>
                            <p class="text-center t-blue pl-sm-5 pr-sm-5 ml-sm-5 mr-sm-5 font-weight-bold" v-for="detail in webinar.webinar_detail" :key="detail.id" v-html="detail.description"></p>

                            <h2 class="text-center title t-blue p-3 pt-sm-5" v-if="splitedDirigidos.length != 0"> Dirigido</h2>
                            <div class="dirigido dirigido-webinar pt-lg-4" v-if="splitedDirigidos.length != 0">
                                <div v-for="(dirigido,index) in splitedDirigidos" :key="dirigido" :class="index == splitedDirigidos.length - 1 ? 'last-line':''" class="right-line col-sm-2 col-12 text-center t-blue d-block d-md-none">
                                    <span>{{dirigido}}</span>
                                </div> 
                                 <VueSlickCarousel :centerMode="splitedDirigidos.length < 6 ? true:false" class="slick-dirigidos" v-bind="Slickdirigidos" >
                                    <div v-for="dirigido in splitedDirigidos" :key="dirigido" class="slick-box-dirigidos col-sm-2 col-12 text-center t-blue">
                                        <span>{{ dirigido }}</span>
                                    </div>                          
                                </VueSlickCarousel>                                      
                            </div>                 
                        </div>                                 
                        <div class="container mb-3 mb-sm-5" v-if="webinar.webinar_sponsors.length == 1 && webinar.webinar_speakers.length == 1">                        
                            <div class="row d-flex justify-content-center">
                                <div class="content mr-sm-5">
                                    <h2 class="text-center title t-blue p-3 pt-sm-5 d-none d-sm-block">Patrocinador</h2>
                                    <div class="d-flex flex-column flex-sm-row justify-content-center">
                                        <div class="d-flex">
                                            <div class="sponsor-div" target="_blank" v-for="sponsor in webinar.webinar_sponsors" :key="sponsor.id" ><div :href="sponsor.url" class="overlay-sponsor"> <b>{{sponsor.name}}</b> <p>{{ sponsor.description }}</p> <a :href="sponsor.url" target="_blank">Visitar el sitio <b-icon icon="globe" class="mr-3" aria-hidden="true"></b-icon></a></div> <img :src="sponsor.image" class="d-block mx-auto sponsor_img p-3" alt=""></div>
                                        </div>
                                    </div>
                                </div>
                                <div class="content ml-sm-5">
                                    <h2 class="text-center title t-blue p-3 pt-sm-5"><span v-if="webinar.webinar_speakers.length > 1">Ponentes</span><span v-else>Ponente</span></h2>
                                    <div class="row d-flex justify-content-center">
                                        <div v-for="speaker in webinar.webinar_speakers" :key="speaker.id" class="ponente text-center pl-3 pr-3">
                                            <img :src="speaker.image" class="img-fluid p-1 pb-2 pb-sm-4 pt-4 p-sm-4" alt="">
                                            <p class="t-blue t-barlow-bold">{{speaker.name}}</p>
                                            <span class="t-blue font-weight-bold">{{ speaker.title }}</span>
                                        </div>                           
                                    </div>
                                </div>
                            </div>                   
                            
                            <h2 class="text-center title t-blue p-3">Descripción</h2>
                            <p class="text-center t-blue pl-sm-5 pr-sm-5 ml-sm-5 mr-sm-5" v-for="detail in webinar.webinar_detail" :key="detail.id" v-html="detail.description"></p>

                            <h2 class="text-center title t-blue p-3 pt-sm-5"  v-if="splitedDirigidos.length != 0">Dirigido</h2>
                            <div class="dirigido pt-sm-4" v-if="splitedDirigidos.length != 0">
                                <div v-for="dirigido in splitedDirigidos" :key="dirigido" :class="index == splitedDirigidos.length - 1 ? 'last-line':''" class="right-line col-sm-2 col-12 text-center t-blue">
                                    <span class="pl-sm-3 pr-sm-3">{{dirigido}}</span>
                                </div> 
                                  <VueSlickCarousel :centerMode="splitedDirigidos.length < 6 ? true:false" class="pt-4 slick-dirigidos" v-bind="Slickdirigidos" >
                                    <div v-for="dirigido in splitedDirigidos" :key="dirigido" class="slick-box-dirigidos col-sm-2 col-12 text-center t-blue">
                                        <span>{{ dirigido }}</span>
                                    </div>                          
                                </VueSlickCarousel>                                                    
                            </div> 
                            
                        </div>
                        <div class="bg-yellow-webinar first-yellow-web">
                            <div class="container pt-4 pt-sm-2 pb-4 pb-sm-0">
                                <h4 class="text-center t-blue" v-html="webinar.webinar_detail[0].lower">
                                    
                                </h4>                                
                            </div>                        
                        </div>
                    </div>
                </b-tab>            

                <b-tab title="Regístrate" >
                    <h1 v-if="webinar.webinar_register[0].title_register" class="text-center title register-title pl-5 pr-5 pl-sm-1 pr-sm-1">{{webinar.webinar_register[0].title_register}}</h1>
                    <div class="d-flex justify-content-center"  v-if="webinar.webinar_register[0].button_url">
                        <a :href="webinar.webinar_register[0].button_url" target="blank" class="btn btn-global btn-pink btn-register mx-auto" :class="daysLeft < 0 ? 'mb-5':''"> {{webinar.webinar_register[0].button_register}} </a>
                    </div>

                    <div v-if="daysLeft > 0" class="franja-yellow text-center pl-3 pr-3">                    
                        <p class="t-blue">Faltan <b class="t-barlow-bold">{{daysLeft}} <span v-if="daysLeft != 1" class="t-barlow-bold">días</span><span class="t-barlow-bold" v-if="daysLeft == 1">día</span></b> para el inicio del webinar</p>
                    </div>
                    <div class="container mb-4">
                        
                        <b-card no-body class="overflow-hidden horizontal-card ml-sm-5 mr-sm-5">
                            <b-row no-gutters>                         
                                <b-col  md="12" lg="6">
                                    <b-card-body class="pt-5">
                                    <b-card-text>
                                        <h3 class="pl-3 pl-lg-4 ml-lg-2">{{webinar.webinar_register[0].title_first}}</h3>
                                    <ul>                                    

                                        <li v-for="first in splitedFirstCard" :key="first">{{first}}</li>
                                        
                                    </ul>
                                    </b-card-text>                                
                                    </b-card-body>
                                </b-col>
                                <b-col  md="12" lg="6" class="bgImg" :style="`background-image:url(${webinar.webinar_register[0].image_first})`">                                
                                </b-col>
                            </b-row>
                        </b-card>

                        <b-card no-body class="overflow-hidden horizontal-card ml-sm-5 mt-5 mr-sm-5 second-card-horizontal">
                            <b-row no-gutters>
                                <b-col md="12" lg="6" class="bgImg" :style="`background-image:url(${webinar.webinar_register[0].image_second})`">                                
                                </b-col>
                                <b-col  md="12" lg="6">
                                    <b-card-body class="pt-5">
                                    <b-card-text>
                                        <h3 class="pl-3 pl-lg-4 ml-lg-2">{{webinar.webinar_register[0].title_second}}</h3>
                                    <ul>
                                        <li v-for="second in splitedSecondCard" :key="second">{{second}}</li>
                                    </ul>
                                    </b-card-text>                                
                                    </b-card-body>
                                </b-col>
                            </b-row>
                        </b-card>
                    </div>                    
                </b-tab>
                <b-tab title="Preguntas frecuentes" class="faq-webinar">
                    <div class="accordion container pl-lg-5 pr-lg-5" role="tablist">
                        <b-card v-for="faq in webinar.webinar_faq" :key="faq.id" no-body class="mb-1 border-0 accordion-card with-line ">
                            <b-card-header header-tag="header" class="p-1" role="tab">
                                <b-button block v-b-toggle="`accordion-${faq.id}`" class="accordion-btn webinar-faq pl-0 pr-0">{{faq.question}}</b-button>
                            </b-card-header>
                            <b-collapse :id="`accordion-${faq.id}`" accordion="my-accordion" role="tabpanel">
                                <b-card-body>                            
                                    <b-card-text>{{faq.answer}}</b-card-text>
                                </b-card-body>
                            </b-collapse>
                        </b-card>
                    </div>
                </b-tab>
                <b-tab title="Contacto">
                    <contact-form :originId="webinar.id" class="event-contact pb-4" originData="WEBINAR" titleContact="Contáctanos"></contact-form>
                    <div class="bg-yellow-webinar second-yellow-web" style="background-image:url(/images/abstract-logo-bg.svg)">
                    <div class="container pt-2 pt-sm-5 pb-0 pb-sm-5">
                        <div class="row">
                        <div class="information col-12 col-sm-6">
                        <h3 class="t-blue t-barlow-bold font-weight-bold">Informes</h3>
                        <p>{{webinar.webinar_contact[0].responsible_reports}}</p>
                        <a target="_blank" :href="`mailto:${webinar.webinar_contact[0].email_reports}`"><img src="/images/mail_blue.png" class="icon"> {{webinar.webinar_contact[0].email_reports}}</a>
                        <a target="_blank" :href="`tel:${webinar.webinar_contact[0].mobile_reports}`"><img src="/images/phone_blue.png" class="icon"> {{webinar.webinar_contact[0].mobile_reports}}</a>
                        </div>
                        <div class="information col-12 col-sm-6">
                        <h3 class="t-blue t-barlow-bold font-weight-bold">Patrocinio</h3>
                        <p>{{webinar.webinar_contact[0].responsible_sponsorship}}</p>
                        <a target="_blank" :href="`mailto:${webinar.webinar_contact[0].email_sponsorship}`"><img src="/images/mail_blue.png" class="icon"> {{webinar.webinar_contact[0].email_sponsorship}}</a>
                        <a target="_blank" :href="`tel:${webinar.webinar_contact[0].mobile_sponsorship}`"><img src="/images/phone_blue.png" class="icon"> {{webinar.webinar_contact[0].mobile_sponsorship}}</a>
                        </div>
                        </div>
                    </div>                        
                    </div>
                </b-tab>
            </b-tabs>
        </client-only>        
  </div>
</template>

<script>
import socialFloat from '@/components/Globals/social-float';
import { ValidationObserver, ValidationProvider } from "vee-validate";
import contactForm from '@/components/Globals/ContactForm';
export default {
    components:{
        socialFloat,
        contactForm,
        ValidationObserver: ValidationObserver,
        ValidationProvider: ValidationProvider      
    },
    head() {
        if(this.webinar){
            return {
            title: this.webinar.title,
            meta: [
                { charset: 'utf-8' },
                { name: 'viewport', content: 'width=device-width, initial-scale=1' },
                { name: 'keywords', content: this.webinar.seo_keyword },
                {
                hid: 'description',
                name: 'description',
                content: this.webinar.seo_description
                },        
                { hid: 'og:type', 
                name: 'og:type', 
                content: 'Evento'
                },
                { hid: 'og:url', 
                name: 'og:url', 
                content: this.baseUrl+'/webinar/'+this.webinar.seo_url
                },
                { hid: 'og:title', 
                name: 'og:title', 
                content: this.webinar.title 
                },
                { hid: 'og:description', 
                name: 'og:description', 
                content: this.webinar.seo_description 
                },        
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image', 
                name: 'og:image', 
                property:'og:image',
                content: this.webinar.seo_image 
                },
                { prefix:"og: http://ogp.me/ns#",
                hid: 'og:image', 
                name: 'og:image', 
                content: this.webinar.seo_image
                },    
                { hid: 'og:image', 
                name: 'og:image', 
                content: this.webinar.seo_image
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
                {
                hid: 'og:image:secure_url',
                property: 'og:image:secure_url',
                content: this.webinar.seo_image
                },
                {
                hid: 'og:image:alt',
                property: 'og:image:alt',
                content: 'Asbanc'
                },
                {
                hid: 'twitter:title',
                name: 'twitter:title',
                content: this.webinar.title
                },
                {
                hid: 'twitter:description',
                name: 'twitter:description',
                content: this.webinar.seo_description
                },
                {
                hid: 'twitter:image',
                name: 'twitter:image',
                content: this.webinar.seo_image
                },
                {
                hid: 'twitter:image:alt',
                name: 'twitter:image:alt',
                content: 'Asbanc'
                } 
            ], 
            }
        }
    },
    async asyncData({ $axios, route }) {
        const webinars = await $axios.$get(`webinars/?seo_url=${route.params.slug}`) 
        const webinar = webinars[0];           
        const baseUrl = process.env.baseUrl;           
        return { webinar,baseUrl }
    },
    computed:{
        splitedDirigidos(){
                var dir = this.webinar.webinar_detail[0];    
                return dir.tagging.split('|');
        },
        splitedFirstCard(){            
            let first = this.webinar.webinar_register[0].tagging_first;
            return first.split('|')
        },
        splitedSecondCard(){
            let second = this.webinar.webinar_register[0].tagging_second;
            return second.split('|')
        }
    },
    methods:{        
        calculatingDayLefts(){
            var date = this.$moment(this.webinar.webinar_detail[0].register_date);
            var current = this.$moment().format('YYYY-MM-DD')
            this.daysLeft = date.diff(current,'days')
        
        },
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
        contactSend(origin){
            var vm = this;
            var fullname = this.form.fullname.split(' ');
            var name = fullname[0];
            var lastname = fullname[1];
            var data = {
                "array_to_create": [
                    {
                        "register_date": this.webinar.register_date,
                        "origin": origin,
                        "title": this.form.reason,
                        "motive": this.form.reason,
                        "comment": this.form.message,
                        "state": 'REGISTERED',
                        "name": name,
                        "last_name": lastname,
                        "mobile": this.form.phone,
                        "email": this.form.email,
                    }
                ]
            }    

            this.$refs.contact.validate().then(success => {
                if (success) {
                    this.$axios.$post('contact/',data).then(function(response){                        
                        if(response){                                                                                  
                            alert('enviado')
                        }else{
                            console.log('Algo ha sucedido..');
                        }           
                    });                   
                }else{
                    alert('Debes completar todos los campos');
                }


                // Wait until the models are updated in the UI
                this.$nextTick(() => {
                    this.$refs.contact.reset();
                });
            });
           
        },
    },
    data(){
        return{        
            daysLeft:0,
            form:{
                fullname:'',
                email:'',
                phone:'',
                reason:''
            },
            politics:'',
            terms:'',
            tabSelected:0,
            tabInfo:[
                {   
                    id:0,
                    title:'Detalle',                    
                },
                {   
                    id:1,
                    title:'Regístrate',                    
                },
                {   
                    id:2,
                    title:'Preguntas frecuentes',                    
                },
                {   
                    id:3,
                    title:'Contacto',                    
                }                         
            ],
            Slickdirigidos:{
                dots: false,
                focusOnSelect: true,
                infinite: true,
                speed: 1000,
                slidesToShow: 5,
                slidesToScroll: 5,
                touchThreshold: 5,
                centerMode:false,
                centerPadding:'20px',                
                arrows:true,   
                dots: true,                
                responsive: [
                    {
                    breakpoint: 1026,
                        settings: {
                            slidesToShow: 4,
                            slidesToScroll: 4,
                            infinite: true,
                            dots: true
                        }
                    },
                    {
                    breakpoint: 768,
                        settings: {
                            slidesToShow: 3,
                            slidesToScroll: 3,                            
                        }
                    },                    
                    {
                    breakpoint: 480,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,
                            centerMode: false
                        }
                    }]
            },
            webinar:[],
            dirigidos:[],
            text: `
            Anim pariatur cliche reprehenderit, enim eiusmod high life accusamus terry
            richardson ad squid. 3 wolf moon officia aute, non cupidatat skateboard dolor
            brunch. Food truck quinoa nesciunt laborum eiusmod. Brunch 3 wolf moon
            tempor, sunt aliqua put a bird on it squid single-origin coffee nulla
            assumenda shoreditch et. Nihil anim keffiyeh helvetica, craft beer labore
            wes anderson cred nesciunt sapiente ea proident. Ad vegan excepteur butcher
            vice lomo. Leggings occaecat craft beer farm-to-table, raw denim aesthetic
            synth nesciunt you probably haven't heard of them accusamus labore VHS.
                `        
        }
    },
    mounted(){
        setTimeout(() => {
            this.calculatingDayLefts()
        }, 1000);
    }
}
</script>

<style lang="scss">
.ponente{
    width:208px;
    height:auto;
    img{
        border-radius: 10px;
        overflow: hidden;      
    }
    p{
        font-size: 20px;
    }
}
.sponsor_img{
    width:100%;
    height:auto;
    max-width: 300px;
    border-radius: 40px 5px 40px 5px;
    @media screen and (max-width:600px) and (orientation:portrait){
        max-width:100%;
    }
}

.information-detail{
    @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
        padding-left:0px!important;
    }
    @media screen and (min-width:600px) and (max-width:900px) and (orientation:landscape){
        padding-left:0px!important;
    }
    @media screen and (min-width:500px) and (max-width:600px) and (orientation:landscape){
        padding-left:25px!important;
    }
    p{
        img{
            width:45px;
            height:30px;
        }
        &.detail-p{
            display: flex;
            flex-direction: row;
            align-items: center;
            img{
                width:45px;
                height:30px;
                @media screen and (max-width:600px){
                    width: 27px;
                    height: 30px;
                }               
            }
        }
    }
    @media screen and (max-width:600px) and (orientation:portrait){
        width:80%;
    }
    p{        
        @media screen and (max-width:600px) and (orientation:portrait){
            display: flex;
            img{
                width:32px;
                height:auto;
                max-height: 35px;
            }
            span{
                display: block;
                padding-left:15px!important;
            }
        }
        @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
            padding-left:0!important;
            span{
                font-size: 12px;
            }
        }
    }
}
.webinar-intern{
    @media screen and (max-width:600px) and (orientation:portrait){
        padding-top:43px!important;
    }
    @media screen and (min-width:800px) and (max-width:900px) and (orientation:landscape){
        .nav{
            max-width:800px;
            .nav-item{
                .nav-link{
                    font-size: 15px;
                    padding:5px 0;
                }
            }
        }
    }
    @media screen and (min-width:1023px) and (max-width:1025px) and (orientation:landscape){
        .nav{            
            .nav-item{
                .nav-link{
                    font-size: 16px;
                    padding:5px 0;
                }
            }
        }
    }
    @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
        padding-top:35px !important;
        .nav{
            max-width:750px;
            .nav-item{
                .nav-link{
                    font-size: 16px;
                    padding:5px 0;
                }
            }
        }
    }
}
.register-title{
    @media screen and (min-width:800px) and (max-width:900px) and (orientation:landscape){
        margin-top:-30px;
    }
    @media screen and (min-width:600px) and (max-width:800px) and (orientation:landscape){
        margin-top:-90px;
    }
    @media screen and (min-width:500px) and (max-width:600px) and (orientation:landscape){
        margin-top:-50px;
    }
    @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
        margin-top:-30px;
    }
}
</style>
