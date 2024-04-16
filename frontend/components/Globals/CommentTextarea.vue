<template>
  <div class="foro-post-comment">
    <ValidationObserver ref="frmComment">
      <b-form-group class="mb-2">
        <ValidationProvider name="Nombre"  rules="required|min:2" v-slot="{ errors,invalid,dirty }">
          <b-form-input  v-model="author"  required  maxlength="100"
              class="input-rounded" placeholder="Tu nombre"
              :class="invalid && dirty || errors[0] ? 'invalid-input':''"
          >
          </b-form-input>
          <span class="msg-error">{{ errors[0] }}</span>
        </ValidationProvider>
        
      </b-form-group>
      <b-form-group>
        <ValidationProvider name="Comentario"  rules="required|min:2" v-slot="{ errors,invalid,dirty }">
          <b-form-textarea v-model="comment" required
            placeholder="Publica tu comentario"
            no-resize
            :class="invalid && dirty || errors[0] ? 'invalid-input':''"
          ></b-form-textarea>
          <span class="msg-error">{{ errors[0] }}</span>
        </ValidationProvider>
        
        <div class="d-flex justify-content-center justify-lg-content-end mt-3">
            <!-- <button class="btn rounded-pill">Cancelar</button> -->
            <button class="btn rounded-pill btn-yellow ml-2" @click="createPostComments()">Publicar</button>
        </div>
      </b-form-group>
    </ValidationObserver>
  </div>
</template>
<script>
  import CommentTextarea from '@/components/Globals/CommentTextarea.vue'
  import { ValidationObserver, ValidationProvider } from "vee-validate";
  export default {
      components:{
          CommentTextarea,
          ValidationObserver,
            ValidationProvider
      },
      props:{
          idPost: Number,
          idCommentParent: Number
      }, 
      data() {
          return {
              comment:'',
              author:''
          }
      },
      async mounted(){     
      
      },
      methods:{
           
        async createPostComments(){
            var valid = await this.$refs.frmComment.validate();
            if(valid){
                this.$nuxt.$loading.start()
                var dataPost = {
                    name : this.author,
                    body : this.comment,
                    parent_response: this.idCommentParent
                };
                
                self = this;
                this.$axios.$post(`/posts/${this.idPost}/comments/create/`, dataPost).then(function(response){                        
                    if(response){      
                      self.author = "";          
                      self.comment = "";
                      self.$emit("updatePostComments")
                      self.$nuxt.$loading.finish()
                      self.$refs.frmComment.reset();  
                    }else{
                        console.log('Algo ha sucedido..');
                    }           
                });       
            }
            
        }
      }
  }
</script>