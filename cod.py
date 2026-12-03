match player_action:
    case "defend":
        if self_health_under_50():
            if heals_left > 0:
                cleanse()
            else:
                basic_atk()
        else:
            basic_atk()
    
    case "recover":
        if boss_health_under_50():
            if self_health_under_50():
                if heals_left > 3:
                    cleanse()
                elif heals_left > 0:
                    if player_health_under_50():
                        cleanse()
                    else:
                        special_atk()
                else:
                    special_atk()
        else:
            if mana_under_50():
                basic_atk()
            else:
                special_atk()
        
    case "spell":
        if mana_under_50():
            if heals_left > 3:
                if self_health_under_50():
                    if player_health_under_50():
                        shield()
                    else:
                        cleanse()
                else:
                    basic_atk()
            elif heals_left > 0:
                if self_health_under_50():
                    if player_health_under_50():
                        basic_atk()
                    else:
                        cleanse()
                else:
                    basic_atk()
            else:
                if self_health_under_50():
                    if player_health_under_50():
                        basic_atk()
                    else:
                        shield()
                else:
                    shield()
        else:
            if heals_left > 3:
                if self_health_under_50():
                    cleanse()
                else:
                    special_atk()
            elif heals_left > 0:
                if self_health_under_50():
                    if player_health_under_50():
                        special_atk()
                    else:
                        cleanse()
                else:
                    special_atk()
            else:
                if self_health_under_50():
                    shield()
                else:
                    if player_health_under_50():
                        special_atk()
                    else:
                        shield()
    
    case "basic_atk":
        if heals_left > 3:
            if self_health_under_50():
                cleanse()
            else:
                if mana_under_50():
                    basic_atk()
                else:
                    if player_health_under_50():
                        special_atk()
                    else:
                        basic_atk()
        elif heals_left > 0:
            if self_health_under_50():
                cleanse()
            else:
                if mana_under_50():
                    shield()
                else:
                    cleanse()
        else:
            if mana_under_50():
                shield()
            else:
                if player_health_under_50():
                    special_atk()
                else:
                    shield()
    
    case _ :
        # make the player input new action