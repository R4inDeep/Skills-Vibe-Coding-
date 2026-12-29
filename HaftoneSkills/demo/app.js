(() => {
  const canvas = document.querySelector('#halftone');
  const ctx = canvas.getContext('2d', { alpha: true });
  const ambient = document.querySelector('#ambient');
  const bg = ambient.getContext('2d');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const controls = Object.fromEntries(['density','scale','speed','force'].map(id => [id, document.getElementById(id)]));
  const outputs = {density:'densityOut',scale:'scaleOut',speed:'speedOut',force:'forceOut'};
  const pointer = {x:0,y:0,down:false,active:false};
  let width=0,height=0,dpr=1,raf=0,last=0,time=0,paused=reduced;
  const params = () => ({step:+controls.density.value, radius:+controls.scale.value/10, speed:+controls.speed.value/10, force:+controls.force.value/10});
  function resize(){
    const rect=canvas.getBoundingClientRect(); dpr=Math.min(window.devicePixelRatio||1,1.7);
    width=rect.width;height=rect.height;canvas.width=Math.round(width*dpr);canvas.height=Math.round(height*dpr);
    ctx.setTransform(dpr,0,0,dpr,0,0);
    ambient.width=Math.round(innerWidth*dpr);ambient.height=Math.round(innerHeight*dpr);
    bg.setTransform(dpr,0,0,dpr,0,0);
  }
  function drawAmbient(){
    bg.clearRect(0,0,innerWidth,innerHeight);
    for(let i=0;i<75;i++){const x=(i*137.5)%innerWidth,y=(i*83.7)%innerHeight;bg.fillStyle=`rgba(255,255,255,${.12+((i*17)%7)/50})`;bg.fillRect(x,y,1,1);}
  }
  function render(now){
    raf=0;if(!paused){const dt=Math.min((now-last)/1000,.05);last=now;time+=dt*params().speed;}
    ctx.clearRect(0,0,width,height);
    const p=params(),cx=width/2,cy=height/2,outer=Math.min(width,height)*.43;
    const px=pointer.x,py=pointer.y;
    for(let y=cy-outer;y<=cy+outer;y+=p.step){
      for(let x=cx-outer;x<=cx+outer;x+=p.step){
        const dx=x-cx,dy=y-cy,dist=Math.hypot(dx,dy),norm=dist/outer;if(norm>1)continue;
        const a=Math.atan2(dy,dx);
        const wave=Math.sin(a*3-time*1.1+norm*8)*.5+.5;
        const ring= Math.sin(norm*19-time*.55)*.5+.5;
        let r=(.55+wave*.65+ring*.22)*p.radius;
        if(pointer.active){const pd=Math.hypot(x-px,y-py),influence=Math.max(0,1-pd/150)*p.force;r*=1+influence*.9;}
        const fade=Math.max(.12,1-norm*.45);
        ctx.beginPath();ctx.arc(x,y,Math.max(.45,r),0,Math.PI*2);ctx.fillStyle=`rgba(255,255,255,${fade})`;ctx.fill();
      }
    }
    if(!paused)raf=requestAnimationFrame(render);
  }
  function start(){if(!raf){last=performance.now();raf=requestAnimationFrame(render);}}
  function update(){Object.entries(controls).forEach(([key,input])=>{document.getElementById(outputs[key]).value=key==='scale'||key==='speed'||key==='force'?(+input.value/10).toFixed(1):input.value;});if(!paused){if(raf)cancelAnimationFrame(raf);raf=0;start();}else render(performance.now());}
  canvas.addEventListener('pointermove',e=>{const r=canvas.getBoundingClientRect();pointer.x=e.clientX-r.left;pointer.y=e.clientY-r.top;pointer.active=true;});
  canvas.addEventListener('pointerleave',()=>{pointer.active=false;pointer.down=false;});
  canvas.addEventListener('pointerdown',e=>{pointer.down=true;canvas.setPointerCapture(e.pointerId);});
  canvas.addEventListener('pointerup',()=>{pointer.down=false;});
  Object.values(controls).forEach(input=>input.addEventListener('input',update));
  document.getElementById('pause').addEventListener('click',e=>{paused=!paused;e.currentTarget.textContent=paused?'PLAY':'PAUSE';if(paused&&raf){cancelAnimationFrame(raf);raf=0;}else start();});
  document.getElementById('reset').addEventListener('click',()=>{controls.density.value=34;controls.scale.value=10;controls.speed.value=7;controls.force.value=10;pointer.active=false;update();});
  const observer=new ResizeObserver(()=>{resize();drawAmbient();update();});observer.observe(canvas);
  document.addEventListener('visibilitychange',()=>{if(document.hidden&&raf){cancelAnimationFrame(raf);raf=0;}else if(!document.hidden&&!paused)start();});
  resize();drawAmbient();update();if(!paused)start();
  window.addEventListener('beforeunload',()=>{if(raf)cancelAnimationFrame(raf);observer.disconnect();});
})();