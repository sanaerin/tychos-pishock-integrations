require("pishock_log.lua")

SpeechEventListener = SpeechEventListener or {}
local mod = SpeechEventListener

if not mod.hookInstalled then
    local originalSubtitleOnCreate = Subtitle_OnCreate

    function Subtitle_OnCreate(subtitleID)
        local text = SubtitleGetText(subtitleID)

        local speaker = SubtitleGetAgentName(subtitleID)
        if speaker == "" then
            speaker = SubtitleGetPrefix(subtitleID)
        end

        PiShockLog.Speech(speaker, text)

        return originalSubtitleOnCreate(subtitleID)
    end

    PiShockLog.Event("SPEECH_HOOKS_INSTALLED")
    mod.hookInstalled = true
end
