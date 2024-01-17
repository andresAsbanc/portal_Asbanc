<template>
    <div>
        <div class="bg-blue-gradient">
            <div class="container">
                <UsersMenu />
                <h6 class="subtitle-yellow mb-2 mb-sm-5">Sistema Nacional de Cuentas Nacionales</h6>
                <h1 class="title d-sm-none">FORMULARIO DE CONTACTO</h1>
                <b-row>
                    <b-col md="5">
                        <div class="mapa-2">
                            <iframe class="iframe" src="https://maps.google.com/?ll=-12.0937899,-77.0060724&z=14&t=m&output=embed" height="500" frameborder="0" style="border:0" allowfullscreen>
                            </iframe>
                        </div>
                    </b-col>
                    <b-col md="7">
                        <h1 class="title d-none d-sm-block">FORMULARIO DE CONTACTO</h1>
                        <ValidationObserver ref="contactUs">
                            <b-form class="row">
                                <div class="col-12 col-sm-6">                                                   
                                    <b-form-group label="Nombre completo">
                                        <ValidationProvider name="Nombre completo"  rules="required|alpha_spaces|min:2" v-slot="{ errors,invalid,dirty }">
                                            <b-form-input
                                            id="Fullname" tabindex="1"
                                            :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                            v-model="form.fullname"
                                            @keypress="onlyLetters"
                                            maxlength="40"                                 
                                            required                                                                                            
                                            ></b-form-input>
                                            <span class="msg-error">{{ errors[0] }}</span>
                                        </ValidationProvider>
                                    </b-form-group>
                                    <b-form-group label="Teléfono">
                                        <ValidationProvider name="Teléfono" :rules="{required:true, numeric: true, min: 7,max: 9}" v-slot="{ errors,invalid,dirty }">
                                            <b-form-input                                                
                                            id="phone" tabindex="3"
                                            type="tel"    
                                            :class="invalid && dirty || errors[0] ? 'invalid-input':''"                                            
                                            v-model="form.phone"
                                            @keypress="onlyNumber" 
                                            maxlength="9"  
                                            required                                           
                                            ></b-form-input>                                            
                                            <span class="msg-error">{{ errors[0] }}</span>
                                        </ValidationProvider>
                                    </b-form-group>
                                </div>
                                <div class="col-12 col-sm-6">
                                    <b-form-group label="Motivo">
                                        <ValidationProvider name="Motivo"  rules="required|alpha_spaces|min:2" v-slot="{ errors,invalid, dirty }">
                                            <b-form-input
                                            id="input-2" tabindex="2"
                                            v-model="form.reason"
                                            :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                            maxlength="50"                                 
                                            @keypress="onlyLetters"
                                            required
                                            ></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                        </ValidationProvider>
                                    </b-form-group>
                                    <b-form-group label="Correo electrónico">
                                        <ValidationProvider name="Correo" rules="required|email" v-slot="{ errors,invalid,dirty }">
                                        <b-form-input
                                        id="email"
                                        v-model="form.email" tabindex="4"
                                        :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                        type="email"
                                        @keypress="emailValidator"
                                        maxlength="50"                                 
                                        required                                       
                                        ></b-form-input>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                        </ValidationProvider>
                                    </b-form-group>     
                                </div>
                                <div class="col-12">
                                    <b-form-group id="input-group-2" label="Comentario">
                                        <ValidationProvider name="Comentario"  rules="required|min:5" v-slot="{ errors,invalid, dirty }">
                                        <b-form-textarea
                                            v-model="form.comment" tabindex="5"
                                            :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                            id="textarea-input"
                                            maxlength="500"
                                            rows="3"
                                            required
                                        ></b-form-textarea>
                                        <span class="msg-error">{{ errors[0] }}</span>
                                        </ValidationProvider>
                                    </b-form-group> 
                                </div>
                                <b-form-group class="mx-auto col-12">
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
                                    Acepto los 
                                    <a type="button" v-b-modal.modal-terminos>Términos y condiciones</a> así como la <a type="button" v-b-modal.modal-politicas>Política de Tratamiento de Datos Personales</a> 
                                    </b-form-checkbox>
                                    </ValidationProvider>
                                    <div class="text-center text-sm-left">
                                        <a href="javascript;" @click.prevent="contactSend('CONTACT')" class="btn btn-yellow rounded-pill mt-4" type="button" variant="primary">{{sendtext}}</a>
                                    </div>
                                    <span class="alert-msj mx-auto d-block">{{messageNotification}}</span>
                                </b-form-group>
                            </b-form>
                        </ValidationObserver>
                    </b-col>
                </b-row>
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
        </div>
        <ModalTerminos />
        <ModalPoliticas />
    </div>
    
  </template>
  
  <script>
  import { ValidationObserver, ValidationProvider } from "vee-validate";
  import UsersMenu from '@/components/Globals/UsersMenu.vue'
  import ModalTerminos from '@/components/Globals/ModalTerminos.vue'
  import ModalPoliticas from '@/components/Globals/ModalPoliticas.vue'

  export default {
      components:{        
          ValidationObserver,
          ValidationProvider,
          UsersMenu,
          ModalTerminos,
          ModalPoliticas
      },
      async asyncData({ $axios }) {     
          const seos = await $axios.$get(`/seo/`)
          const seo  = seos.filter((seo) => seo.origin == 'CONTACT')                     
          const contactoInfo = await $axios.$get(`/other-pages/`)   
          return { contactoInfo,seo }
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
                        "register_date": this.$moment().format('YYYY-MM-DD'),
                        "motive": this.form.reason,
                        "comment": this.form.comment,
                        "state": 'REGISTERED',
                        "name": this.form.fullname,                            
                        "mobile": this.form.phone,
                        "email": this.form.email,
                      }          
              const regEmail = /^(([^<>()[\]\\.,;:\s@"]+(\.[^<>()[\]\\.,;:\s@"]+)*)|(".+"))@((\[[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\])|(([a-zA-Z\-0-9]+\.)+[a-zA-Z]{2,}))$/;
         
              if(valid){
                
                  if(vm.politics == "accepted"   
                        && vm.form.fullname.length > 2 
                        && vm.form.phone.length >= 7 && vm.form.phone.length <= 9 
                        && regEmail.test(vm.form.email) 
                        && vm.form.reason != ''
                        && vm.form.comment != ''
                        ){            
                  vm.messageNotification = ''
                  vm.$axios.$post('cnif/contact/',data).then(function(response){                       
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
                              vm.politics = ''   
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
    // .title {
    //     font-size: 50px;
    //     font-weight: 700;
    // }
      .mapa-2{
          position: relative;
          max-height: 500px;
          border-radius: 5px;
        border-top-left-radius: 60px;
        border-bottom-right-radius: 60px;
        overflow: hidden;
          @media screen and (max-width:600px) {
            //   top:-30px;
            margin-bottom: 2rem;
            max-height: 202px;
            border-top-left-radius: 30px;
            border-bottom-right-radius: 30px;
          }
          .iframe{
              width:100%;
              @media screen and (max-width:600px) {
                //   margin-top:200px;
              }
          }
      }
    .form-group {
        legend {
            color: #ffff;
            font-family: 'Roboto-flex';
            font-size: 12px;
            font-weight: 500;
        }
        input.form-control {
            height: 33px;
            border-radius: 20px;
            border: none;
            font-size: 14px;
        }
        textarea {
            border-radius: 20px;
            height: 102px;
            resize: none;
        }
    }
    .custom-checkbox {
        .custom-control-label {
            color: #fff;
            font-family: Roboto-flex;
            font-size: 12px;
            font-weight: 500;
            a {
                color: #fff !important;
                font-weight: 500;
            }
        }
    }
</style>