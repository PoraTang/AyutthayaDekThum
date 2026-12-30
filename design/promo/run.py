import bpy,sys,os,runpy,glob
R=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); a=sys.argv[sys.argv.index('--')+1:]
def gpu():
    p=bpy.context.preferences.addons['cycles'].preferences
    for t in ('OPTIX','CUDA','HIP','ONEAPI','METAL'):
        try: p.compute_device_type=t; p.get_devices()
        except Exception: continue
        d=[x for x in p.devices if x.type==t]
        if d:
            for x in p.devices: x.use=x.type==t
            return t+' '+d[0].name
if a[0]=='join':
    D=sorted(glob.glob(R+'/pr/fr/*/*.jpg')); print('frames',len(D))
    if len(D)!=1321: print('NOT COMPLETE: run START.bat again'); sys.exit(1)
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; im=bpy.data.images.load(D[0]); r.resolution_x,r.resolution_y=im.size; r.resolution_percentage=100; r.fps=24; sc.frame_start=1; sc.frame_end=len(D); sc.view_settings.view_transform='Standard'
    e=sc.sequence_editor_create(); S=e.strips if hasattr(e,'strips') else e.sequences; end=lambda q,n:setattr(q,'frame_final_duration',n); f0=1
    dur=[len(glob.glob(f'{R}/pr/fr/{k:02d}/*.jpg')) for k in range(1,18)]
    def text(name,start,stop,fi,fo):
        q=S.new_image(name,f'{R}/text/ov_{name}.png',3,start,fit_method='FIT'); end(q,max(2,stop-start)); q.blend_type='ALPHA_OVER'
        for fr,v in ((start,0),(start+fi,1),(max(start+fi+1,stop-1-fo),1),(stop-1,0)): q.blend_alpha=v; q.keyframe_insert('blend_alpha',frame=fr)
    for k,n in enumerate(dur,1):
        p=sorted(glob.glob(f'{R}/pr/fr/{k:02d}/*.jpg')); q=S.new_image(f's{k}',p[0],1 if k%2 else 2,f0); [q.elements.append(os.path.basename(x)) for x in p[1:]]; end(q,n); q.color_saturation=1.12
        if k==17: text('17a',f0+11,f0+n,6,10)
        else: text(f'{k:02d}',f0+{1:17,2:22,8:38}.get(k,3),f0+n,5,2)
        if k==17:
            q=S.new_image('b','%s/text/ov_17b.png'%R,4,f0+60,fit_method='FIT'); end(q,n-60); q.blend_type='ALPHA_OVER'
            for fr,v in ((f0+60,0),(f0+70,1),(f0+n-11,1),(f0+n-1,0)): q.blend_alpha=v; q.keyframe_insert('blend_alpha',frame=fr)
        f0+=n
    S.new_sound('snd',R+'/snd.wav',5,1)
    if hasattr(r.image_settings,'media_type'): r.image_settings.media_type='VIDEO'
    r.image_settings.file_format='FFMPEG'; f=r.ffmpeg; f.format='MPEG4'; f.codec='H264'; f.constant_rate_factor='HIGH'; f.gopsize=24; f.audio_codec='AAC'; f.audio_bitrate=192; r.filepath=R+'/promo.mp4'; r.use_file_extension=False; bpy.ops.render.render(animation=True); print('DONE',r.filepath); sys.exit()
g=gpu(); print('### GPU:',g or 'NOT FOUND - using CPU (slow)',flush=True); print('### shot',a[0],'of 17',flush=True)
os.environ.update(P=R,REPO=R,HERO=R+'/VerseModel.blend',RES=os.environ.get('RES','1080,1920,24'))
if g: os.environ['GPU']='1'
sys.argv=['film.py',a[0],'full']; sys.path.insert(0,R+'/pr'); runpy.run_path(R+'/pr/film.py',run_name='__main__')
