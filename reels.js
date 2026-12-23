/* Reels feature. Local uploads remain on this device/browser only. */
(function(){
  const upload = document.getElementById("reelsUpload");
  const feed = document.getElementById("reelsFeed");
  const status = document.getElementById("reelsStatus");
  if(!upload || !feed || !status) return;

  let reels = [];
  let observer = null;

  upload.addEventListener("change", event => {
    const files = Array.from(event.target.files || []).filter(file => file.type.startsWith("video/"));
    files.forEach(file => reels.push({
      file, url: URL.createObjectURL(file), name: file.name,
      liked: false, likes: 0, comments: []
    }));
    render();
    status.textContent = files.length ? files.length + " video(s) added. Videos are stored locally in this browser session." : "Choose a video file.";
    upload.value = "";
  });

  function render(){
    if(observer) observer.disconnect();
    feed.innerHTML = "";
    if(!reels.length){
      feed.innerHTML = '<div class="reels-empty">🎥 No Reels yet. Upload your first video.</div>';
      return;
    }

    reels.forEach((reel, index) => {
      const card = document.createElement("article");
      card.className = "reel-card";

      const video = document.createElement("video");
      video.src = reel.url;
      video.loop = true;
      video.muted = true;
      video.playsInline = true;
      video.preload = "metadata";
      video.addEventListener("click", () => {
        if(video.paused) video.play().catch(()=>{});
        else video.pause();
      });

      const actions = document.createElement("div");
      actions.className = "reel-actions";

      const like = document.createElement("button");
      like.textContent = "❤️ " + reel.likes;
      if(reel.liked) like.classList.add("liked");
      like.onclick = () => {
        reel.liked = !reel.liked;
        reel.likes += reel.liked ? 1 : -1;
        like.textContent = "❤️ " + reel.likes;
        like.classList.toggle("liked", reel.liked);
      };

      const comment = document.createElement("button");
      comment.textContent = "💬 " + reel.comments.length;
      comment.onclick = () => {
        const value = prompt("Write your comment:");
        if(value && value.trim()){
          reel.comments.push(value.trim());
          comment.textContent = "💬 " + reel.comments.length;
          alert("Comment added on this device.");
        }
      };

      const sound = document.createElement("button");
      sound.textContent = "🔇 Sound";
      sound.onclick = () => {
        video.muted = !video.muted;
        sound.textContent = video.muted ? "🔇 Sound" : "🔊 Sound";
      };

      const share = document.createElement("button");
      share.textContent = "↗ Share";
      share.onclick = async () => {
        try{
          if(navigator.share && reel.file){
            await navigator.share({title:"AI Photo Studio Reel", files:[reel.file]});
          }else if(navigator.clipboard){
            await navigator.clipboard.writeText(location.href);
            alert("Website link copied. This does not upload the video.");
          }else{
            alert("Sharing is not supported by this browser.");
          }
        }catch(error){}
      };

      const remove = document.createElement("button");
      remove.textContent = "🗑 Delete";
      remove.onclick = () => {
        video.pause();
        URL.revokeObjectURL(reel.url);
        reels.splice(index, 1);
        render();
        status.textContent = "Reel removed.";
      };

      actions.append(like, comment, sound, share, remove);
      const caption = document.createElement("div");
      caption.className = "reel-caption";
      caption.textContent = "🎬 " + reel.name;
      card.append(video, actions, caption);
      feed.appendChild(card);
    });

    observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        const video = entry.target;
        if(entry.isIntersecting) video.play().catch(()=>{});
        else video.pause();
      });
    }, {root:feed, threshold:0.65});
    feed.querySelectorAll("video").forEach(video => observer.observe(video));
  }
})();