require("pishock_log.lua")

PlayerEventListener = PlayerEventListener or {}
local mod = PlayerEventListener

mod.playerName = "Player"

if not mod.hooksInstalled then
    local originalHandleLoss = HumanPlayer.HandleLoss
    local originalBustOut = HumanPlayer.BustOut

    HumanPlayer.HandleLoss = function(self, ...)
        if self:GetName() == mod.playerName then
            if self:IsAllIn() then
                PiShockLog.Event("PLAYER_LOST_ALL_IN")
            else
                PiShockLog.Event("PLAYER_LOST")
            end
        end

        return originalHandleLoss(self, ...)
    end

    HumanPlayer.BustOut = function(self, ...)
        if self:GetName() == mod.playerName then
            PiShockLog.Event("PLAYER_BUSTED")
        end

        return originalBustOut(self, ...)
    end

    mod.hooksInstalled = true
    PiShockLog.Event("EVENT_HOOKS_INSTALLED")
end
