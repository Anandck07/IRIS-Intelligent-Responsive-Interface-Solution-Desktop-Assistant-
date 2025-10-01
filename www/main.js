$(document).ready(function () {

    eel.init()()

    $('.text').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "bounceIn",
        },
        out: {
            effect: "bounceOut",
        },

    });

    // Siri configuration
    var siriWave = new SiriWave({
        container: document.getElementById("siri-container"),
        width: 800,
        height: 200,
        style: "ios9",
        amplitude: "1",
        speed: "0.30",
        autostart: true
      });

    // Siri message animation
    $('.siri-message').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "fadeInUp",
            sync: true,
        },
        out: {
            effect: "fadeOutUp",
            sync: true,
        },

    });

    // mic button click event

    $("#MicBtn").click(function () { 
        eel.playAssistantSound()
        $("#Oval").attr("hidden", true);
        $("#SiriWave").attr("hidden", false);
        eel.allCommands()()
    });
    
    // Face recognition toggle buttons (if you want UI buttons)
    $("#FaceAuthOn").click(function () {
        eel.allCommands("turn on face recognition")
    });
    
    $("#FaceAuthOff").click(function () {
        eel.allCommands("turn off face recognition")
    });
    
    $("#FaceAuthStatus").click(function () {
        eel.allCommands("face recognition status")
    });


    function doc_keyUp(e) {
        // this would test for whichever key is 40 (down arrow) and the ctrl key at the same time

        if (e.key === 'j' && e.metaKey) {
            eel.playAssistantSound()
            $("#Oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);
            eel.allCommands()()
        }
    }
    document.addEventListener('keyup', doc_keyUp, false);

    // to play assisatnt 
    function PlayAssistant(message) {

        if (message != "") {

            $("#Oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);
            eel.allCommands(message);
            $("#chatbox").val("")
            $("#MicBtn").attr('hidden', false);
            $("#SendBtn").attr('hidden', true);

        }

    }

    // toogle fucntion to hide and display mic and send button 
    function ShowHideButton(message) {
        if (message.length == 0) {
            $("#MicBtn").attr('hidden', false);
            $("#SendBtn").attr('hidden', true);
        }
        else {
            $("#MicBtn").attr('hidden', true);
            $("#SendBtn").attr('hidden', false);
        }
    }

    // key up event handler on text box
    $("#chatbox").keyup(function () {

        let message = $("#chatbox").val();
        ShowHideButton(message)
    
    });
    
    // send button event handler
    $("#SendBtn").click(function () {
    
        let message = $("#chatbox").val()
        PlayAssistant(message)
    
    });
    

    // enter press event handler on chat box
    $("#chatbox").keypress(function (e) {
        key = e.which;
        if (key == 13) {
            let message = $("#chatbox").val()
            PlayAssistant(message)
        }
    });


    
    // Close settings modal
    $("#closeSettings").click(function () {
        $("#settingsModal").hide();
    });
    
    // Face recognition toggle buttons
    $("#enableFaceAuth").click(function () {
        eel.enableFaceAuth();
    });
    
    $("#disableFaceAuth").click(function () {
        eel.disableFaceAuth();
    });
    
    // Function to update face auth status in UI
    function updateFaceAuthStatus(status) {
        console.log("Updating face auth status to:", status);
        if (status === "Enabled" || status === "enabled") {
            $("#faceAuthStatus").text("Enabled").css("color", "#00ff00");
        } else if (status === "Disabled" || status === "disabled") {
            $("#faceAuthStatus").text("Disabled").css("color", "#ff0000");
        } else {
            $("#faceAuthStatus").text("Unknown").css("color", "#ffaa00");
        }
    }
    
    // Global function to update status (can be called from Python)
    window.updateFaceAuthStatus = updateFaceAuthStatus;
    
    // Expose function to Python
    eel.expose(updateFaceAuthStatus);
    
    // Function to check and display current face auth status
    function checkFaceAuthStatus() {
        console.log("Checking face auth status...");
        // Use direct function for more reliable status checking
        eel.getFaceAuthStatus();
    }
    
    // Check status when settings modal opens
    $("#SettingsBtn").click(function () {
        $("#settingsModal").show();
        // Add a small delay to ensure modal is fully loaded
        setTimeout(function() {
            checkFaceAuthStatus();
        }, 100);
    });
    
    // Also check status when page loads
    $(document).ready(function() {
        // Set initial status based on config file
        // This will be updated by the status check command
        setTimeout(function() {
            checkFaceAuthStatus();
        }, 2000);
    });

});