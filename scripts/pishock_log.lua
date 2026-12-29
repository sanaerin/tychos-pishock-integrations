PiShockLog = PiShockLog or {}

local logs = PiShockLog

local function clean(value)
    return string.gsub(tostring(value or ""), "[\r\n\t]", " ")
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

function logs.NewLog(event, value, value2)
    local line = os.date("%Y-%m-%d %H:%M:%S") .. "\t" .. clean(event)

    if value then
        line = line .. "\t" .. clean(value)
    end

    if value2 then
        line = line .. "\t" .. clean(value2)
    end

    write(line .. "\n")
end

function logs.Event(event, value) -- triggers when game event happens (new game, loss, all in loss)
    logs.NewLog(event, value)
end

function logs.Speech(speaker, dialogue) -- grab character speech from subtitles + text
    logs.NewLog("SPEECH", speaker, dialogue)
end

return logs
