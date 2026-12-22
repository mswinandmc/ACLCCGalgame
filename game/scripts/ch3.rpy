label ch3:
    play sound "snd_screen_wipe_in.wav"
    scene bg home_night with wipeadofai

    nvl clear
    gra.nvl "{at}[mc.nvl]{/at} 诶，{w=0.25}话说\n{w=1.0}你对做魔改谱感不感兴趣？"
    mc.nvl "我？"
    gra.nvl "对啊 {w=0.5}毕竟都加入ACLC了"
    gra.nvl "要不要试试水？"
    yangsy.nvl "诶 {w=0.25}话不能这么说\n{w=1.0}咱们ACLC又不是每位成员必须会做魔改才行"
    yangsy.nvl "[mc.nvl]不想做的话也没关系的（"
    gra.nvl "也不是所有人都拥有做出优质魔改所需的想象力和创造力的"
    yangsy.nvl "诶但是 {w=0.5}话又说回来了\n{w=0.5}凡事总有第一次嘛"
    nona.nvl "我们都很期待你能做出自己的作品哦？"
    dwen.nvl "也许会有其他成员都想不到的点子呢"
    gra.nvl "毕竟不尝试一下的话\n{w=0.5}谁又能知道你会不会成为下一个出名的魔改作者呢？"
    gra.nvl "总之，{w=0.5}看你了{w=1.0}{nw}"

    $ variables["want_to_do_curse"] = None
    menu(nvl=True):
        "不知道该怎么做":
            $ variables["want_to_do_curse"] = True
            call ch3_do_curse from _call_ch3_do_curse
        
        "不是很想做":
            $ variables["want_to_do_curse"] = False
            call ch3_dont_do_curse from _call_ch3_dont_do_curse
    
    stop music fadeout 1.0
    play sound "snd_screen_wipe_out.wav"
    scene black with wipeadofai

    with Pause(1.0)

    play sound "snd_screen_wipe_in.wav"
    scene bg home_night with wipeadofai
    
    play music "mus_astral_calm.mp3"
    $ renpy.notify("♪ ms_win_and_mc - Astral Calm")

    nvl clear
    nona.nvl "[[level.zip]\n{w=1.0}我的新魔改做好了！\n{w=1.0}哪个好宝宝帮我测试一下呀"
    yangsy.nvl "Yangsy试试？（"
    nona.nvl "谢谢Yangsy！\n{w=1.0}我喜欢你！"
    myworldzycpc.nvl.comment """
    下面这两行后续剧情可以用，主角就怃说喜欢这件事询问的时候，这里先埋个伏笔"
    \nmc.nvl "？？？"
    \ngra.nvl "哈，这是[nona]的习惯用语而已，别误会了（"
    """

    return


label ch3_do_curse:

    mc.nvl "我\n{w=1.0}不太清楚该怎么做魔改"
    yangsy.nvl "啊这个简单\n{w=0.5}不会的地方问我们就行（"
    mc.nvl "好吧"

    mc.nvl "那么我应该从哪一步开始呢？"
    gra.nvl "通常而言的话，{w=0.5}首先要构思魔改效果"
    gra.nvl "也就是关卡标题中所描述的规则"
    yangsy.nvl "一开始就去找灵感{......}总感觉不太合适"
    yangsy.nvl "或许还是先熟悉制作流程比较好一些？"
    gra.nvl "那要不这样\n{w=1.0}我们挑个现成的魔改效果，{w=0.5}你用它去魔改一张现成的谱面"
    gra.nvl "如何？"
    myworldzycpc.nvl.comment "话说你是不是忘了我也是新来的（"
    yangsy.nvl.comment "没忘，{w=0.25}所以Yangsy换人说了（（"
    yangsy.nvl "好主意"
    # yangsy.nvl "咱们也有段时间没做过多效果魔改了\n{w=0.5}毕竟都在给自己的系列构思新魔改效果（"
    gra.nvl "那这样的话第一步就是魔改谱面\n{w=1.0}就是打开现有的关卡 {w=0.5}然后根据魔改效果来调整轨道"
    gra.nvl "然后第二步是使用音频编辑软件\n{w=0.5}将音乐剪辑得与魔改后的关卡节奏相符合"
    gra.nvl "最后再调整一下视觉效果就完工了"
    mc.nvl "有头绪了\n{w=0.5}谢谢Grafrustix"
    gra.nvl "不用谢"
    yangsy.nvl "Yangsy稍微想了想\n{w=0.5}用8-X螃蟹魔改5-X怎么样？"
    gra.nvl "感觉可以，{w=0.5}并不是很难，{w=0.25}工作量也不大"
    gra.nvl "就这么办了"
    yangsy.nvl "那Yangsy发一份5-X到群里"
    yangsy.nvl "{a=call:ch3_save_file}[[文件]5-X.zip{/a}{fast}"

    # mc.nvl "话说{......}{w=0.5}可以教我怎么做吗？\n{w=1.0}我现在连怎么改音乐都不会"
    # nona.nvl "是啊，我还在用Au改音乐呢"
    # yangsy.nvl "你那是特例（"

    # mc.nvl "我会争取做出属于自己的魔改的"
    # yangsy.nvl "嗯 {w=0.25}勇气可嘉（"
    # gra.nvl "那我们就等着你发作品的那一天了哦？"
    # myworldzycpc.nvl "😰"

    # mc.nvl "话说，{w=0.25}刚刚听小绿君说的那些，{w=0.5}感觉好可怕……"
    # gra.nvl "没事的，{w=0.25}做魔改一开始踩坑很正常"
    # yangsy.nvl "我们这些魔改作者也都或多或少踩过些坑的"
    # yangsy.nvl "但正是因为踩过这些坑\n{w=0.5}我们才会知道哪里有坑 {w=0.25}以及该怎么躲开它们"
    # mc.nvl "这样吗"
    # gra.nvl "嗯，{w=0.25}希望你能在踩坑的过程中不断学习，{w=0.5}走过这段坑坑洼洼的路，{w=0.5}迎接你的将是光明大道"

    return


label ch3_dont_do_curse:

    mc.nvl "我\n{w=1.0}暂时还不太想做"
    mc.nvl "和大家在一起就足够了"
    yangsy.nvl "意料之中呢 {w=1.0}不过没关系（"
    gra.nvl "无论做不做魔改，{w=0.5}我们ACLC都一样欢迎你！"

    # myworldzycpc.nvl "太好了，吓得我都不敢说话了…"
    # yangsy.nvl "至于吗…\n[['''.gif]"

    return


label ch3_save_file:
    python:
        if renpy.variant("pc"):
            CopyToAnyway("UnknownFile", "UnknownFile")
        elif renpy.variant("android"):
            for attempt in range(3):
                if is_external_storage_manager():
                    break
                request_all_files_access()
                renpy.pause(2.0)
            if is_external_storage_manager():
                release_file_quietly("UnknownFile", "UnknownFile")
            else:
                release_file_quietly("UnknownFile", "UnknownFile")
        # 先这么写，以后按剧情来改
    return