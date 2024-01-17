<template>
  <div>
      <div class="bg-gray contact-container service-bg-gray">
          <div class="container">
                <h2 v-if="titleContact" class="title">{{titleContact}}</h2>
                <div>
                    <ValidationObserver ref="contactUs">
                    <b-form   class="col-12 row">
                        <div class="col-12 col-sm-6">                                                                               
                            <b-form-group>
                                <ValidationProvider name="Nombre completo"  rules="alpha_spaces|required|min:2" v-slot="{ errors,invalid, dirty }">
                                    <b-form-input
                                    id="Fullname"
                                    :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                    v-model="form.fullname"
                                    placeholder="Nombre completo"    
                                    maxlength="40"                                 
                                    @keypress="onlyLetters"
                                    required                                                                                            
                                    ></b-form-input>
                                    <span class="msg-error">{{ errors[0] }}</span>
                                </ValidationProvider>
                            </b-form-group>
                              <b-form-group>
                                <ValidationProvider name="Teléfono" :rules="{ required:true,numeric: true, min: 7,max: 9}" v-slot="{ errors,invalid, dirty }">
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
                                <ValidationProvider name="Correo" rules="email|required" v-slot="{ errors,invalid, dirty }">
                                <b-form-input
                                id="email"
                                v-model="form.email"
                                :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                type="email"
                                placeholder="Correo"   
                                @keypress="emailValidator"
                                maxlength="40"                                   
                                required                                       
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                                </ValidationProvider>
                            </b-form-group>                                                        
                        </div>
                        <div class="col-12 col-sm-6">                                              
                            <b-form-group v-if="titleMotive"> 
                                <ValidationProvider v-if="motive" name="Motivo"  rules="required|alpha_spaces|min:2" v-slot="{ errors,invalid,dirty }">
                                    <b-form-input
                                    id="input-2"
                                    v-model="form.reason"
                                    :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                    placeholder="Motivo" 
                                    @keypress="onlyLetters"  
                                    maxlength="30"                                 
                                    required
                                    ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                                </ValidationProvider> 
                                <ValidationProvider v-else rules="excluded:null|required" name="Tarifa" v-slot="{ errors, invalid, dirty }">                               
                                    <b-form-select :class="invalid && dirty || errors[0] ? 'invalid-input':''" required class="form-control" v-model="form.reason">
                                        <b-form-select-option :value="null" disabled>{{titleMotive}}</b-form-select-option>
                                        <b-form-select-option :value="listCategory.category_one">{{listCategory.category_one}}</b-form-select-option>
                                        <b-form-select-option v-if="listCategory.category_two" :value="listCategory.category_two">{{listCategory.category_two}}</b-form-select-option>
                                        <b-form-select-option v-if="listCategory.category_three" :value="listCategory.category_three">{{listCategory.category_three}}</b-form-select-option>
                                        <b-form-select-option v-if="listCategory.category_four" :value="listCategory.category_four">{{listCategory.category_four}}</b-form-select-option>
                                    </b-form-select> 
                                    <span class="msg-error combo-error category-error">{{ errors[0] }}</span>
                                </ValidationProvider>                                                       
                            </b-form-group>
                            <b-form-group v-else>
                                <ValidationProvider name="Motivo"  rules="required|alpha_spaces|min:2" v-slot="{ errors,invalid,dirty }">
                                    <b-form-input
                                    id="input-2"
                                    v-model="form.reason"
                                    :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                    placeholder="Motivo" 
                                    @keypress="onlyLetters"  
                                    maxlength="30"                                 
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
                        <b-form-group class="mx-auto pt-4 pt-sm-2 mb-0">
                            <ValidationProvider name="Términos y condiciones"  rules="required" v-slot="{ errors }">
                            <b-form-checkbox
                                id="checkbox-1"
                                v-model="terms"
                                name="checkbox-1"
                                value="accepted"
                                unchecked-value="not_accepted"
                                class="original-check"
                                :class="errors[0] != null ? 'invalid-input':''"
                            >
                            He leído y acepto los <nuxt-link target="_blank" to="/terminos-y-condiciones">términos y condiciones</nuxt-link>                              
                            </b-form-checkbox>
                            <!-- <span class="msg-error">{{ errors[0] }}</span> -->
                            </ValidationProvider>
                            <ValidationProvider name="Políticas de privacidad"  rules="required" v-slot="{ errors }">
                                <b-form-checkbox
                                    id="checkbox-2"
                                    v-model="politics"
                                    name="checkbox-2"
                                    value="accepted"
                                    unchecked-value="not_accepted"
                                    :class="errors[0] != null ? 'invalid-input':''"
                                    class="original-check"
                                >
                                He leído y acepto las <nuxt-link target="_blank" to="/politicas-de-privacidad">políticas de privacidad</nuxt-link>
                                </b-form-checkbox>
                            </ValidationProvider>
                            <b-button @click.prevent="contactSend(originData)" class="btn-global btn-pink mx-auto d-flex justify-content-center mt-4" type="button" variant="primary">{{sendtext}}</b-button>
                            <span class="alert-msj contact-msj">{{messageNotification}}</span>
                        </b-form-group>
                    </b-form> 
                    </ValidationObserver>                   
                </div>
          </div>
      </div>
        <div class="modal-info">                    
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
</template>

<script>
import { ValidationObserver, ValidationProvider } from "vee-validate";
export default {
    components:{
            ValidationObserver,
            ValidationProvider
    },
    methods:{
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
            if(this.isService){
                var data = {
                    "name": this.form.fullname,                
                    "mobile": this.form.phone,
                    "email": this.form.email,
                    "comment": this.form.comment,
                    "type": this.serviceType,
                    "service": this.serviceId,
                    "updated_user": "-",
                    "asbanc_comment": "-"
                }
            }else{
                var data = {
                    "array_to_create": [
                        {
                            "register_date": this.$moment().format('YYYY-MM-DD'),
                                "origin": origin,
                                "origin_id":this.originId,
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
            }                                  
            const regEmail = /^(([^<>()[\]\\.,;:\s@"]+(\.[^<>()[\]\\.,;:\s@"]+)*)|(".+"))@((\[[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\])|(([a-zA-Z\-0-9]+\.)+[a-zA-Z]{2,}))$/;
            if(valid){
                 if(vm.politics == "accepted" && vm.terms == "accepted" && vm.form.fullname.length > 2 && vm.form.comment.length >= 5 && vm.form.phone.length >= 7 && vm.form.phone.length <= 9 && regEmail.test(vm.form.email) && vm.form.reason != ''){            
                vm.messageNotification = ''
                if(this.isService){
                    vm.$axios.$post('contacts/',data).then(function(response){                                            
                    if(response.status_code == 200 || response.status_code == 201){       
                        vm.messageNotification = ''     
                        vm.showModal()                                                                        
                        vm.sendtext = 'Enviar'
                        vm.form.fullname = ''
                        vm.form.reason = null
                        vm.form.phone = ''
                        vm.form.comment = ''
                        vm.form.email = '' 
                        setTimeout(() => {
                            vm.$refs.contactUs.reset();  
                            vm.terms = ''  
                            vm.politics = ''
                        }, 100);                       
                    }else{
                        console.log('Algo ha sucedido..');
                        vm.messageNotification = 'Error'
                    }           
                }); 
                }else{
                    vm.$axios.$post('contact/',data).then(function(response){                      
                    if(response.status_code == 200 || response.status_code == 201){      
                        vm.messageNotification = ''     
                        vm.showModal()                                                                        
                        vm.sendtext = 'Enviar'
                        vm.form.fullname = ''
                        vm.form.reason = null
                        vm.form.phone = ''
                        vm.form.comment = ''
                        vm.form.email = '' 
                        setTimeout(() => {
                            vm.$refs.contactUs.reset();  
                            vm.terms = ''  
                            vm.politics = ''
                        }, 100);                       
                    }else{
                        console.log('Algo ha sucedido..');
                        vm.messageNotification = 'Error'
                    }           
                }); 
                }
            }else{
                vm.messageNotification = 'Debes completar todos los campos'
            }
            }
        }, 
    },
    props:{
        originData:String,
        titleContact:String,
        titleMotive:String,
        motive:Boolean,
        listCategory:Object,
        isService:Boolean,
        serviceType:Number,
        serviceId:Number,
        originId:Number
    },
    data(){
        return{
            form:{
                fullname:'',
                email:'',
                phone:'',
                reason:null,
                comment:''
            },
            politics:'',
            terms:'',
            sendtext:'Enviar',
            messageNotification:''
        }
    }
}
</script>

<style lang="scss">
.original-check{
    .custom-control-input{
        z-index: 10;
    }
}
</style>