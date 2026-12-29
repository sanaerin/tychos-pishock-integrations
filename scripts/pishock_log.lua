PiShockLog = PiShockLog or {}

local logs = PiShockLog

local function clean(value)
    value = tostring(value or "")
    return string.gsub(value, "[\r\n\t]", " ")
end

local function write(line)
    local f = io.open("pishock_events.txt", "a")
    if not f then
        return false
    end

    f:write(line)
    f:close()
    return true
end

function logs.NewLog(event, value)
    write(os.date("%Y-%m-%d %H:%M:%S") .. "\t" .. clean(event) .. "\t" .. clean(value) .. "\n")
end

function logs.Event(event, value) -- triggers when game event happens (new game, loss, all in loss)
    logs.NewLog(event, value)
end

function logs.Speech(speaker, dialogue) -- grab character speech from subtitles + text
    logs.NewLog("SPEECH", clean(speaker) .. "\t" .. clean(dialogue))
end

return logs
