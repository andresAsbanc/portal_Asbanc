<template>
  <div>
      <div>
          <h1 class="title title mb-4 mt-0 pt-4 pt-md-0 pb-4 pb-sm-2 d-block d-lg-none">Contacto</h1>
      </div>
        <div class="mapa mt-3" >
                <iframe class="iframe" src="https://maps.google.com/?ll=-12.0937899,-77.0060724&z=14&t=m&output=embed" height="600" frameborder="0" style="border:0" allowfullscreen>
                        
                </iframe>
                <div class="bg-pink">
                    <h2 class="pb-4">Mesa de partes</h2>                    
                    <p class="pb-2"><img class="pr-2" src="/images/mail.png" alt=""> {{contactoInfo[0].contact_email}}</p>
                    <p class="pb-2"><img class="pr-2" src="/images/map-select.png" alt="">  <span>{{contactoInfo[0].contact_address}}</span></p>
                    <p class="pb-0 mb-0"><img class="pr-2" src="/images/phone-ring.png" alt=""> {{contactoInfo[0].contact_mobile}}</p>
                </div>
        </div>
        <div class="bg-gray contact-container contact-gray">
            <div class="container">
                <h2 class="title">Formulario de contacto</h2>
                    <div>
                        <ValidationObserver ref="contactUs">
                            <b-form   class="col-12 row">
                            <div class="col-12 col-sm-6">                                                   
                                <b-form-group>
                                    <ValidationProvider name="Nombre completo"  rules="required|alpha_spaces|min:2" v-slot="{ errors,invalid,dirty }">
                                        <b-form-input
                                        id="Fullname"
                                        :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                        v-model="form.fullname"
                                        @keypress="onlyLetters"
                                        maxlength="40"                                 
                                        placeholder="Nombre completo"    
                                        required                                                                                            
                                        ></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-form-group>
                                <b-form-group>
                                    <ValidationProvider name="Teléfono" :rules="{required:true, numeric: true, min: 7,max: 9}" v-slot="{ errors,invalid,dirty }">
                                        <b-form-input                                                
                                        id="phone"
                                        type="tel"    
                                        :class="invalid && dirty || errors[0] ? 'invalid-input':''"                                            
                                        v-model="form.phone"
                                        placeholder="Teléfono" 
                                        @keypress="onlyNumber" 
                                        maxlength="9"  
                                        required                                           
                                        ></b-form-input>                                            
                                        <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-form-group>

                                <b-form-group>
                                    <ValidationProvider name="Correo" rules="required|email" v-slot="{ errors,invalid,dirty }">
                                    <b-form-input
                                    id="email"
                                    v-model="form.email"
                                    :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                    type="email"
                                    @keypress="emailValidator"
                                    placeholder="Correo"     
                                    maxlength="50"                                 
                                    required                                       
                                    ></b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-form-group>                                                        
                            </div>
                            <div class="col-12 col-sm-6">
                                                
                                <b-form-group>
                                    <ValidationProvider name="Motivo"  rules="required|alpha_spaces|min:2" v-slot="{ errors,invalid, dirty }">
                                        <b-form-input
                                        id="input-2"
                                        v-model="form.reason"
                                        :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                        placeholder="Motivo"
                                        maxlength="50"                                 
                                        @keypress="onlyLetters"
                                        required
                                        ></b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-form-group>
                                <b-form-group id="input-group-2">
                                    <ValidationProvider name="Comentario"  rules="required|min:5" v-slot="{ errors,invalid, dirty }">
                                    <b-form-textarea
                                        v-model="form.comment"
                                        :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                        id="textarea-input"
                                        placeholder="Comentario"
                                        maxlength="500"
                                        rows="3"
                                        required
                                    ></b-form-textarea>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                    </ValidationProvider>
                                </b-form-group>                            
                            </div>
                            <b-form-group class="mx-auto ">
                                <ValidationProvider name="Términos y condiciones"  rules="required" v-slot="{ errors }">
                                <b-form-checkbox
                                    id="checkbox-1"
                                    v-model="terms"
                                    name="checkbox-1"
                                    ref="terms"
                                    value="accepted"
                                    unchecked-value="not_accepted"
                                    :class="errors[0] != null ? 'invalid-input':''"
                                >
                                He leído y acepto los <nuxt-link target="_blank" to="/terminos-y-condiciones">términos y condiciones</nuxt-link>
                                </b-form-checkbox>
                                </ValidationProvider>
                                <ValidationProvider name="Políticas de privacidad"  rules="required" v-slot="{ errors }">
                                <b-form-checkbox
                                    id="checkbox-2"
                                    v-model="politics"
                                    name="checkbox-2"
                                    ref="politics"
                                    value="accepted"
                                    unchecked-value="not_accepted"
                                    :class="errors[0] != null ? 'invalid-input':''"
                                >
                                He leído y acepto las <nuxt-link target="_blank" to="/politicas-de-privacidad">políticas de privacidad</nuxt-link>
                                </b-form-checkbox>
                                </ValidationProvider>
                                <b-button @click.prevent="contactSend('CONTACT')" class="btn-global btn-pink mx-auto d-flex justify-content-center mt-4" type="button" variant="primary">{{sendtext}}</b-button>
                                <span class="alert-msj mx-auto d-block">{{messageNotification}}</span>
                            </b-form-group>
                            </b-form>
                        </ValidationObserver>
                    </div>
                </div>
        </div>
        <div>                
        <b-modal modal-class="modal-thanks" hide-header ref="my-modal" centered hide-footer>
        <div class="d-block text-center">
            <img src="/images/check-like.png" alt="">
            <h3 class="pl-4 pr-4">                
               <span>¡Gracias! Registro exitoso</span><br>
                Nos comunicaremos contigo
            </h3>
        </div>
        <b-button class="mt-3 bottom-btn-close" block @click="hideModal">Cerrar</b-button>        
        </b-modal>
        </div>
		<whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
  </div>
</template>

<script>
import Whatsapp from '~/components/Globals/whatsapp.vue'
import { ValidationObserver, ValidationProvider } from "vee-validate";
export default {
    components:{        
        ValidationObserver,
        ValidationProvider,
		Whatsapp
    },
    async asyncData({ $axios }) {     
        const seos = await $axios.$get(`/seo/`)
        const seo  = seos.filter((seo) => seo.origin == 'CONTACT')                     
        const otherPages = await $axios.$get(`/other-pages/`)                 
        const contactoInfo = await $axios.$get(`/other-pages/`)   
        return { contactoInfo,seo, otherPages }
    },
    head() {    
          return {
              title: this.seo[0].seo_title,
              meta: [
              { charset: 'utf-8' },
              { name: 'viewport', content: 'width=device-width, initial-scale=1' },
              {
                  hid: 'description',
                  name: 'description',
                  content: this.seo[0].seo_description
              },
              {
                  hid: 'keywords',
                  name: 'keywords',
                  content: this.seo[0].seo_keyword
              },
              { hid: 'og:image', name: 'og:image', content: this.seo[0].seo_image }
              ],       
          }
    },
    data(){
        return{
             form:{
                fullname:'',
                email:'',
                phone:'',
                reason:'',
                comment:''
            },
            politics:'',
            terms:'',
            sendtext:'Enviar',
            notOk: true,
            messageNotification:''
        }
    }, 
    methods:{
         allFulled(){             
            if(this.terms && this.politics && this.form.fullname.length > 0 && this.form.email.length > 0 && this.form.phone.length > 0 && this.form.reason.length > 0){                
                this.notOk = false
            }else{                
                this.notOk = true
            }
        },
        onlyNumber ($event) {            
            let keyCode = ($event.keyCode ? $event.keyCode : $event.which);
            if ((keyCode < 48 || keyCode > 57) && keyCode !== 46) { 
                $event.preventDefault();
            }
        },
        onlyLetters ($event) {         
            let keyCode = ($event.keyCode ? $event.keyCode : $event.which);              
            if (!(keyCode > 64 && keyCode < 91 || keyCode > 96 && keyCode < 123 || keyCode === 32 || keyCode === 241 || keyCode > 202 && keyCode < 251)) {                 
                $event.preventDefault();
            }
        },
          emailValidator($event){
            var re = /[A-Z0-9a-z@\._-]/.test($event.key);
            if (!re) {
                $event.preventDefault();
                return false;
            }
        },
        hideModal() {
            this.$refs['my-modal'].hide()
        },
        showModal() {
            this.$refs['my-modal'].show()
        },
        async contactSend(origin){
            var vm = this;            
            var valid = await this.$refs.contactUs.validate();                        
            var data = {
                "array_to_create": [
                    {
                        "register_date": this.$moment().format('YYYY-MM-DD'),
                            "origin": origin,
                            "origin_id":0,
                            "title": this.form.reason,
                            "motive": this.form.reason,
                            "comment": this.form.comment,
                            "state": 'REGISTERED',
                            "name": this.form.fullname,                            
                            "mobile": this.form.phone,
                            "email": this.form.email,
                    }
                ]
            }                        
            const regEmail = /^(([^<>()[\]\\.,;:\s@"]+(\.[^<>()[\]\\.,;:\s@"]+)*)|(".+"))@((\[[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\])|(([a-zA-Z\-0-9]+\.)+[a-zA-Z]{2,}))$/;
            if(valid){
                if(vm.politics == "accepted" && vm.terms == "accepted" && vm.form.fullname.length > 2 && vm.form.phone.length >= 7 && vm.form.phone.length <= 9 && regEmail.test(vm.form.email) && vm.form.reason != ''){            
                vm.messageNotification = ''
                vm.$axios.$post('contact/',data).then(function(response){                       
                    if(response.status_code == 200){       
                        vm.messageNotification = ''   
                        vm.showModal()                                                                        
                        vm.sendtext = 'Enviar'
                        vm.form.fullname = ''
                        vm.form.reason = ''
                        vm.form.phone = ''
                        vm.form.comment = ''
                        vm.form.email = '' 
                        setTimeout(() => {
                            vm.$refs.contactUs.reset();  
                            vm.terms = ''  
                            vm.politics = ''   
                            vm.$refs.terms.classList.remove('invalid-input')
                            vm.$refs.politics.classList.remove('invalid-input')
                        }, 100);                  
                    }else{
                        console.log('Algo ha sucedido..');
                        vm.messageNotification = 'Error'
                    }           
                }); 
            }else{
                vm.messageNotification = 'Debes completar todos los campos'
            }
            }
        }, 
    }
}
</script>

<style lang="scss">
    .contact-gray{            
            position: relative;            
            z-index: 4;
            margin-top: -20px;
            padding-top: 40px;
            top: 0;     
            border-radius: 0;                   
            @media screen and (max-width:500px) {
                margin-top:-35px;                
            }
    }
    .mapa{
        position: relative;
        @media screen and (max-width:600px) {
            top:-30px;
        }
        .iframe{
            width:100%;
            @media screen and (max-width:600px) {
                margin-top:200px;
            }
        }
        .bg-pink{
            position:absolute;
            left:0;
            right:0;
            top:25%;
            margin:0 auto;
            width:410px;
            height:281px;
            background: #F142AF;
            border-radius: 50px 0px;
            z-index: 1;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-content: center;
            align-items: center;
            @media screen and (max-width:600px) {
                border-radius: 0;
                top:0%;
                width:100%;
            }
            h2{
                color:white;
                text-align: center;
            }
            p{
                color:white;
                text-align: left;
                width:75%;
                display: flex;
                align-content: center;
                align-items: center;
                img{
                    display: block;
                    width:40px;
                    height:auto;
                    max-height:50px;
                }
                span{
                    display:block;
                }
                @media screen and (max-width:600px) {
                    width:80%;
                }
            }
        }
    }
</style>