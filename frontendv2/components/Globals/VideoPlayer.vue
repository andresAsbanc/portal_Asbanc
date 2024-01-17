<template>
  <div>
    <video class="videoIOS" v-if="validationDevice" controls="true" preload="true" playsinline muted>
       <source :src="srcVideo+'#t=0.001'" type="video/mp4">
    </video>
      <div v-else class="video-player-box"
         :playsinline="playsinline"
         @play="onPlayerPlay($event)"
         @pause="onPlayerPause($event)"
         @ended="onPlayerEnded($event)"
         @loadeddata="onPlayerLoadeddata($event)"
         @waiting="onPlayerWaiting($event)"
         @playing="onPlayerPlaying($event)"
         @timeupdate="onPlayerTimeupdate($event)"
         @canplay="onPlayerCanplay($event)"
         @canplaythrough="onPlayerCanplaythrough($event)"
         @ready="playerReadied"
         @statechanged="playerStateChanged($event)"
         v-video-player:myVideoPlayer="playerOptions">
    </div>
  </div>
</template>

<script>
 export default {
     props:{
         srcVideo:String
     },
    data () {
      return {
        // component options
        playsinline: true,        
        // videojs options
        playerOptions: {
          muted: false,
          language: 'es',
          playbackRates: [0.7, 1.0,1.3, 1.5,1.7, 2.0],
          sources: [{
            type: "video/mp4",
            src: this.srcVideo
          }],          
          // poster: "/images/img_card_2.jpg",
        },
        validationDevice:''
      }
    },
    created(){
      if (process.browser){
        this.validationDevice = !window.MSStream && /iPad|iPhone|iPod/.test(navigator.userAgent);      
      }
    },
    mounted() {
      console.log('this is current player instance object', this.myVideoPlayer)
    },
    methods: {
      // listen event
      onPlayerPlay(player) {
        // console.log('player play!', player)
      },
      onPlayerPause(player) {
        // console.log('player pause!', player)
      },
      onPlayerEnded(player) {
        // console.log('player ended!', player)
      },
      onPlayerLoadeddata(player) {
        // console.log('player Loadeddata!', player)
      },
      onPlayerWaiting(player) {
        // console.log('player Waiting!', player)
      },
      onPlayerPlaying(player) {
        // console.log('player Playing!', player)
      },
      onPlayerTimeupdate(player) {
        // console.log('player Timeupdate!', player.currentTime())
      },
      onPlayerCanplay(player) {
        // console.log('player Canplay!', player)
      },
      onPlayerCanplaythrough(player) {
        // console.log('player Canplaythrough!', player)
      },
      // or listen state event
      playerStateChanged(playerCurrentState) {
        // console.log('player current update state', playerCurrentState)
      },
      // player is ready
      playerReadied(player) {
        // console.log('example 01: the player is readied', player)
      }
    }
  }
</script>

<style>

</style>